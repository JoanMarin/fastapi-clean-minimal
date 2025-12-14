# FastAPI — Minimal Clean Architecture


Plantilla mínima para comenzar con FastAPI usando Clean Architecture. Por defecto usa SQLite; para producción cambia a PostgreSQL o la DB que prefieras.


## Requisitos
- Python 3.10+
- Git (opcional)


## Instalación local


```bash
python3 -m venv .venv
source .venv/bin/activate # macOS / Linux
.venv\Scripts\activate # Windows (PowerShell)


pip install -r requirements.txt

## Instalación docker

sudo docker build -t fastapi-orders .
sudo docker run -d -p 8000:8000 --name fastapi-orders fastapi-orders
