# 📊 IntelliBusiness Suite

![Python](https://img.shields.io/badge/python-3.12+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-05998b.svg)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.4+-orange.svg)

Ecosistema **full-stack** de inteligencia de negocio y automatización (BPA & BI). La Suite integra y amplía dos proyectos anteriores: [BPAR System](https://github.com/Skar25-dev/business-process-automation-reports) (informes automáticos por correo) y [StockWise AI](https://github.com/Skar25-dev/StockWise-AI) (previsión de demanda y recomendación de compras).

> **Datos de demostración.** Todos los datos son **generados** con `seed_suite.py`; no son ventas reales.
> El modelo demuestra el sistema completo (datos, modelo, API, panel y alertas), pero su error sobre estos
> datos **no es una medida de rendimiento real**.

---

## 🚀 Propuesta de valor

1. **Automatiza el presente:** genera y distribuye informes sin intervención humana.
2. **Predice el futuro:** usa aprendizaje automático para proyectar la demanda del próximo mes.
3. **Sugiere acciones:** propone cantidades de compra a partir de la demanda prevista y un margen de seguridad.

---

## ✨ Funcionalidades

✅ **Automatización híbrida:** planificador que envía a diario un correo con el informe adjunto y alertas predictivas.  
✅ **Alertas por días de cobertura:** avisa solo de los productos cuyo stock cubre menos de 3 días de demanda prevista, ordenados por urgencia.  
✅ **Modelo predictivo:** Random Forest con variables de calendario y retardos de ventas (error medio de ~1,5 unidades sobre los datos de demostración generados).  
✅ **Dashboard:** Chart.js con horizontes de predicción de 24 horas y 30 días.  
✅ **Asistente de compras:** stock de seguridad, sugerencias de reposición y estados de stock (crítico, bajo, óptimo).  
✅ **Informes multiformato:** Excel (`.xlsx`) y PDF.  
✅ **Configuración sin código:** panel web para destinatarios, horarios, márgenes de stock y columnas de datos.

---

## 📸 Capturas

### Inicio
![Inicio](docs/screenshots/dashboard_suite.png)

### Reportes
![Reportes](docs/screenshots/reports.png)

### Predicciones y asistente de compras
![Predicciones](docs/screenshots/inventory_logic.png)

### Ajustes
![Ajustes](docs/screenshots/ajustes.png)

### Correo con alertas de la IA
![Correo](docs/screenshots/email_received.png)

---

## 🏗️ Arquitectura

```text
[ Usuario ] <───► [ Dashboard Web ] ◄───► [ Panel de Control ]
                           │                      │
                           ▼                      ▼
[ FastAPI ] ◄───► [ Background Tasks ] ◄───► [ settings.json ]
      │                    │                      │
      ▼                    ▼                      ▼
[ SQL DB ] ───► [ Pandas & ML Engine ] ───► [ PDF/Excel ] ───► [ Email SMTP ]
```

## 📂 Estructura del proyecto

```text
├── app/
│   ├── ai/                 # Modelos y lógica de Machine Learning
│   │   ├── trainer.py            # Entrenamiento y evaluación
│   │   ├── predictor.py          # Motor de inferencia recursiva
│   │   └── model_store/          # Modelos serializados (.pkl)
│   ├── services/           # Lógica de negocio
│   │   ├── report_service.py     # Informes dinámicos
│   │   ├── ai_service.py         # Análisis de stock y predicción
│   │   ├── email_service.py      # Envío SMTP asíncrono
│   │   └── scheduler_service.py  # Tareas programadas y alertas
│   ├── utils/              # Generadores de Excel/PDF
│   ├── templates/          # Vistas Jinja2
│   ├── static/             # CSS
│   ├── main.py             # Punto de entrada
│   ├── models.py           # Esquema relacional
│   └── config.py           # Configuración (Pydantic)
├── config/                 # Ajustes persistentes del usuario
├── data/                   # Base de datos SQLite local (se crea sola, no se versiona)
├── reports/                # Historial de archivos generados
├── tests/                  # Tests automatizados (pytest)
├── scripts/manual_checks/  # Comprobaciones manuales (envían email, usan la BD real...)
├── docs/                   # Capturas
├── .github/workflows/      # CI: tests + build de la imagen Docker
├── Dockerfile
├── docker-compose.yml      # App + PostgreSQL
├── .env.example            # Plantilla de secretos
├── seed_suite.py           # Datos de demo (¡borra los datos existentes!)
├── run.sh                  # Arranque rápido
├── requirements.txt
└── requirements-dev.txt    # pytest, httpx
```

## 🛠️ Tecnologías

- **Backend:** Python 3.12, FastAPI, SQLAlchemy
- **IA/ML:** scikit-learn (Random Forest), Pandas, NumPy, Joblib
- **Frontend:** Jinja2, Bootstrap 5, Chart.js, JavaScript (Fetch API)
- **Automatización:** APScheduler, FastAPI-Mail
- **Informes:** Openpyxl (Excel), ReportLab (PDF)
- **Infraestructura:** Docker, PostgreSQL, GitHub Actions

## ⚙️ Instalación y puesta en marcha

```bash
git clone https://github.com/Skar25-dev/IntelliBusiness-Suite.git
cd IntelliBusiness-Suite
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Configuración de secretos: copia `.env.example` a `.env` y rellena las credenciales SMTP y de base de datos.

Datos de demostración y modelo:

```bash
python seed_suite.py          # genera datos de demo (borra los existentes)
python -m app.ai.trainer      # entrena el modelo
```

Arranque:

```bash
./run.sh
```

La aplicación queda en http://localhost:8000.

### 🐳 Con Docker (app + PostgreSQL)

```bash
cp .env.example .env          # rellena POSTGRES_PASSWORD (y los datos SMTP para enviar emails)
docker compose up --build

# Primera vez: datos de demo + entrenar el modelo (el seed BORRA los datos existentes)
docker compose exec app python seed_suite.py
docker compose exec app python -m app.ai.trainer
```

La app queda en http://localhost:8000. Las tablas se crean al arrancar. Dentro de Docker, `DB_TYPE=postgresql` y `POSTGRES_HOST=db` tienen prioridad sobre `config/settings.json`. Hasta que entrenes el modelo, la página de predicciones responde con un aviso (HTTP 503) en lugar de romper la app.

### 🧪 Tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

Los tests usan SQLite en memoria y entrenan un modelo pequeño en una carpeta temporal, así que no tocan tus datos, tu modelo real ni envían correos. GitHub Actions los ejecuta en cada push y pull request.

---

Desarrollado por Daniel Sánchez Daneri.