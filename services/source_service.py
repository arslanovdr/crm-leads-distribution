from sqlalchemy.orm import Session
from database.models import Source, Operator, OperatorSourceConfig
from schemas.source import SourceCreate
from typing import Optional, List, Tuple

class SourceService:
    @staticmethod
    def create_source(db: Session, source_data: SourceCreate) -> Source:
        """Создать новый источник (бот)"""
        db_source = Source(**source_data.dict())
        db.add(db_source)
        db.commit()
        db.refresh(db_source)
        return db_source
    
    @staticmethod
    def get_source(db: Session, source_id: int) -> Optional[Source]:
        """Получить источник по ID"""
        return db.query(Source).filter(Source.id == source_id).first()
    
    @staticmethod
    def list_sources(db: Session) -> List[Source]:
        """Получить список всех источников"""
        return db.query(Source).all()
    
    @staticmethod
    def add_operator_to_source(db: Session, source_id: int, operator_id: int, weight: float = 1.0) -> OperatorSourceConfig:
        """Добавить оператора к источнику с указанным весом"""
        config = OperatorSourceConfig(
            source_id=source_id,
            operator_id=operator_id,
            weight=weight
        )
        db.add(config)
        db.commit()
        db.refresh(config)
        return config
    
    @staticmethod
    def get_operators_for_source(db: Session, source_id: int) -> List[Tuple[Operator, float]]:
        """Получить список операторов для источника и их веса"""
        configs = db.query(OperatorSourceConfig).filter(
            OperatorSourceConfig.source_id == source_id
        ).all()
        
        result = []
        for config in configs:
            operator = db.query(Operator).filter(Operator.id == config.operator_id).first()
            if operator:
                result.append((operator, config.weight))
        
        return result