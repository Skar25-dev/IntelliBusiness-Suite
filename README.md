# IntelliBusiness Suite

Herramienta de automatización e inteligencia de negocio: genera informes programados en Excel y PDF, los envía por correo y prevé la demanda con un modelo de aprendizaje automático para recomendar compras.

Integra y amplía dos proyectos anteriores: [BPAR System](https://github.com/Skar25-dev/business-process-automation-reports) (informes automáticos por correo) y [StockWise AI](https://github.com/Skar25-dev/StockWise-AI) (previsión de demanda y recomendación de compras).

## Datos de demostración

Todos los datos son **generados** con `seed_suite.py`; no son ventas reales. El modelo de previsión demuestra el sistema completo (datos, modelo, API y panel), pero su error sobre estos datos **no es una medida de rendimiento real**.

## Funcionalidades

- Informes en Excel (`.xlsx`) y PDF, generados y enviados por correo de forma programada.
- Modelo Random Forest de previsión de demanda, con horizontes de 24 horas y 30 días.
- Panel con Chart.js para consultar las previsiones.
- Asistente de compras con stock de seguridad: sugerencias de reposición y alertas de rotura de stock.
- Panel de configuración web: destinatarios, horarios, márgenes de stock y columnas de datos.

## Tecnologías

- **Backend:** Python 3.12, FastAPI, SQLAlchemy
- **Datos y ML:** Pandas, NumPy, scikit-learn, Joblib
- **Frontend:** Jinja2, Bootstrap 5, Chart.js
- **Automatización:** APScheduler, FastAPI-Mail
- **Informes:** Openpyxl, ReportLab

## Instalación

```bash
git clone https://github.com/Skar25-dev/IntelliBusiness-Suite.git
cd IntelliBusiness-Suite
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Crea un archivo `.env` en la raíz con las credenciales de correo (SMTP) y, si procede, de la base de datos:

<!-- VERIFICAR: sustituye por los nombres reales de variables de app/config.py -->
```
MAIL_USERNAME=tu_correo@ejemplo.com
MAIL_PASSWORD=tu_contraseña_o_clave_de_aplicación
MAIL_FROM=tu_correo@ejemplo.com
MAIL_SERVER=smtp.ejemplo.com
MAIL_PORT=587
```

Genera los datos de demostración y entrena el modelo:

```bash
python seed_suite.py
python app/ai/trainer.py
```

Arranca la aplicación:

```bash
./run.sh
```

<!-- VERIFICAR: puerto real de run.sh -->
Abre http://localhost:8000.

## Pruebas

```bash
pytest
```

## Estructura

```
app/
  ai/          entrenamiento, predicción y modelos guardados
  services/    informes, análisis con IA, correo y planificador
  utils/       generadores de Excel y PDF
  templates/   vistas Jinja2
  static/      estilos
  main.py, models.py, config.py
config/        ajustes persistentes del usuario
seed_suite.py  genera datos de demostración
run.sh         arranca la aplicación
```

## Capturas

![Inicio](docs/screenshots/dashboard_suite.png)
![Reportes](docs/screenshots/reports.png)
![Predicciones y asistente de compras](docs/screenshots/inventory_logic.png)
![Ajustes](docs/screenshots/ajustes.png)
![Correo con alertas de la IA](docs/screenshots/email_received.png)