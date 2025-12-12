from fastapi import FastAPI
from app.api.routes import router as user_router
from app.core.config import settings
from app.db.session import init_db


app = FastAPI(title=settings.APP_NAME)


app.include_router(user_router)


@app.on_event("startup")
def on_startup():
    # sólo para desarrollo: crear tablas automáticamente
    init_db()
