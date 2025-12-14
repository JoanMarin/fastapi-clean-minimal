from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api.routes import router as orders_router
from app.core.config import settings
from app.db.session import engine
from app.db.base import Base
from app.db import models as orm_models


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title=settings.APP_NAME, lifespan=lifespan)
app.include_router(orders_router)
