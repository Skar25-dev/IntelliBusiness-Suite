import logging

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from app.config import settings
from app.database import SessionLocal
from app.models import Product
from app.services.ai_service import AIService
from app.services.email_service import EmailService
from app.services.report_service import ReportService

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

COBERTURA_MINIMA_DIAS = 3  # alertar solo si el stock cubre menos de estos días
JOB_ID = "daily_report_job"

_scheduler = None


async def scheduled_report_job():
    logger.info("🤖 Robot: Iniciando tarea programada...")
    db = SessionLocal()
    try:
        report_service = ReportService(db)
        path = report_service.get_report(report_type=settings.default_report_type)

        ai_service = AIService()
        products = db.query(Product).all()

        alertas = []
        for p in products:
            analysis = ai_service.predict_next_month_demand(db, p.id)
            if not analysis or analysis["recommendation"] <= 0:
                continue
            ventas_dia = analysis["forecast_30d"] / 30
            dias = analysis["current_stock"] / ventas_dia if ventas_dia > 0 else float("inf")
            if dias < COBERTURA_MINIMA_DIAS:
                alertas.append((dias, analysis))

        alertas.sort(key=lambda a: a[0])  # más urgentes primero

        body = "Hola,\n\nAdjunto encontrarás el reporte empresarial generado automáticamente por la suite.\n\n"

        if alertas:
            body += "🚨 ALERTAS DE STOCK PREDICTIVAS (IA):\n"
            body += (f"Productos cuyo stock cubre menos de {COBERTURA_MINIMA_DIAS} días "
                     "según la demanda prevista:\n\n")
            for dias, a in alertas:
                body += (f"- ⚠️ {a['product_name']}: stock actual {a['current_stock']} uds "
                         f"(cubre ~{dias:.1f} días). "
                         f"Demanda prevista a 30 días: {a['forecast_30d']} uds. "
                         f"Se recomienda comprar {a['recommendation']} uds.\n")
            body += "\n"
        else:
            body += (f"✅ Ningún producto tiene menos de {COBERTURA_MINIMA_DIAS} días "
                     "de cobertura de stock.\n\n")

        body += "Saludos,\nIntelliBusiness Suite."

        if path:
            email_service = EmailService()
            await email_service.send_report_email(file_path=path, body=body)
            logger.info("📧 Robot: Reporte y alertas de IA enviados.")

    except Exception as e:
        logger.error(f"❌ Robot: Error en la tarea: {e}")
    finally:
        db.close()


def start_scheduler():
    global _scheduler
    scheduler = AsyncIOScheduler()

    hour, minute = settings.report_schedule.strip().split(":")

    scheduler.add_job(
        scheduled_report_job,
        "cron",
        hour=int(hour),
        minute=int(minute),
        id=JOB_ID,
    )

    scheduler.start()
    _scheduler = scheduler
    logger.info(f"🚀 Robot configurado para las {hour}:{minute} todos los días.")
    return scheduler


def reload_scheduler(new_hour: str):
    """Cambia la hora del reporte diario sin reiniciar la aplicación."""
    if _scheduler is None:
        logger.warning("El planificador no está iniciado; no se puede recargar.")
        return
    hour, minute = new_hour.strip().split(":")
    _scheduler.reschedule_job(JOB_ID, trigger="cron", hour=int(hour), minute=int(minute))
    logger.info(f"🔁 Robot reprogramado para las {hour}:{minute} todos los días.")