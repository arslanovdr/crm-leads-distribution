from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from schemas.source import SourceCreate, SourceResponse
from services.source_service import SourceService

router = APIRouter(prefix="/sources", tags=["sources"])

@router.post("/", response_model=SourceResponse)
def create_source(source_data: SourceCreate, db: Session = Depends(get_db)):
    """Создать новый источник (бот)"""
    return SourceService.create_source(db, source_data)

@router.get("/{source_id}", response_model=SourceResponse)
def get_source(source_id: int, db: Session = Depends(get_db)):
    """Получить источник по ID"""
    source = SourceService.get_source(db, source_id)
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")
    return source

@router.get("/", response_model=list[SourceResponse])
def list_sources(db: Session = Depends(get_db)):
    """Получить список всех источников"""
    return SourceService.list_sources(db)

@router.post("/{source_id}/operators/{operator_id}")
def add_operator_to_source(source_id: int, operator_id: int, weight: float = 1.0, db: Session = Depends(get_db)):
    """Добавить оператора к источнику с весом"""
    source = SourceService.get_source(db, source_id)
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")
    
    config = SourceService.add_operator_to_source(db, source_id, operator_id, weight)
    return {"status": "ok", "config_id": config.id}