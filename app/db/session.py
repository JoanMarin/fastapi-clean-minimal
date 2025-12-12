from sqlmodel import SQLModel, create_engine, Session
from typing import Generator
from app.core.config import settings


engine = create_engine(
    settings.DATABASE_URL,
    echo=True,
    connect_args=(
        {"check_same_thread": False}
        if settings.DATABASE_URL.startswith("sqlite")
        else {}
    ),
)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session


# helper to create tables in dev
def init_db():
    SQLModel.metadata.create_all(engine)
