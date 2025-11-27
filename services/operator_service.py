from sqlalchemy.orm import Session
from database.models import Operator
from schemas.operator import OperatorCreate, OperatorUpdate
from typing import List, Optional

class OperatorService:
    @staticmethod
    def create_operator(db: Session, operator_data: OperatorCreate) -> Operator:
        """Создать нового оператора"""
        db_operator = Operator(**operator_data.dict())
        db.add(db_operator)
        db.commit()
        db.refresh(db_operator)
        return db_operator
    
    @staticmethod
    def get_operator(db: Session, operator_id: int) -> Optional[Operator]:
        """Получить оператора по ID"""
        return db.query(Operator).filter(Operator.id == operator_id).first()
    
    @staticmethod
    def list_operators(db: Session, only_active: bool = False) -> List[Operator]:
        """Получить список всех операторов (опционально - только активные)"""
        query = db.query(Operator)
        if only_active:
            query = query.filter(Operator.is_active == True)
        return query.all()
    
    @staticmethod
    def update_operator(db: Session, operator_id: int, update_data: OperatorUpdate) -> Optional[Operator]:
        """Обновить параметры оператора"""
        db_operator = OperatorService.get_operator(db, operator_id)
        if not db_operator:
            return None
        
        update_dict = update_data.dict(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(db_operator, key, value)
        
        db.commit()
        db.refresh(db_operator)
        return db_operator
    
    @staticmethod
    def get_operator_load(db: Session, operator_id: int) -> int:
        """Получить текущую нагрузку оператора (количество активных контактов)"""
        db_operator = OperatorService.get_operator(db, operator_id)
        if not db_operator:
            return 0
        return db_operator.current_load()