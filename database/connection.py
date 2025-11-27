from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from typing import Generator

# Базовый класс для всех моделей
Base = declarative_base()

# Создаём engine
# Используем SQLite (in-memory для тестов, или файл):
DATABASE_URL = "sqlite:///./crm_leads.db"
# для тестов: "sqlite:///:memory:"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # для SQLite
    echo=False  # True для debug вывода SQL запросов
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db() -> Generator:
    """Зависимость FastAPI для получения БД сессии"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Инициализация всех таблиц в БД"""
    Base.metadata.create_all(bind=engine)