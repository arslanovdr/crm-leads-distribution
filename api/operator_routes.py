from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from schemas.operator import OperatorCreate, OperatorUpdate, OperatorResponse
from services.operator_service import OperatorService

router = APIRouter(prefix="/operators", tags=["operators"])

@router.post("/", response_model=OperatorResponse)
def create_operator(operator_data: OperatorCreate, db: Session = Depends(get_db)):
    """Создать нового оператора"""
    return OperatorService.create_operator(db, operator_data)

@router.get("/{operator_id}", response_model=OperatorResponse)
def get_operator(operator_id: int, db: Session = Depends(get_db)):
    """Получить оператора по ID"""
    operator = OperatorService.get_operator(db, operator_id)
    if not operator:
        raise HTTPException(status_code=404, detail="Operator not found")
    return operator

@router.get("/", response_model=list[OperatorResponse])
def list_operators(only_active: bool = False, db: Session = Depends(get_db)):
    """Получить список всех операторов"""
    return OperatorService.list_operators(db, only_active)

@router.patch("/{operator_id}", response_model=OperatorResponse)
def update_operator(operator_id: int, update_data: OperatorUpdate, db: Session = Depends(get_db)):
    """Обновить оператора"""
    operator = OperatorService.update_operator(db, operator_id, update_data)
    if not operator:
        raise HTTPException(status_code=404, detail="Operator not found")
    return operator