from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from ..config import DB_URL
from .models import Base

engine = create_engine(DB_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(engine, expire_on_commit=False)


def init_db() -> None:
    Base.metadata.create_all(engine)
