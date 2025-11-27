from sqlalchemy.orm import Session
from database.models import Lid
from schemas.lid import LidCreate
from typing import Optional

class LidService:
    @staticmethod
    def create_lid(db: Session, lid_data: LidCreate) -> Lid:
        """Создать нового лида"""
        db_lid = Lid(**lid_data.dict())
        db.add(db_lid)
        db.commit()
        db.refresh(db_lid)
        return db_lid
    
    @staticmethod
    def get_lid_by_external_id(db: Session, external_id: str) -> Optional[Lid]:
        """Найти лида по external_id"""
        return db.query(Lid).filter(Lid.external_id == external_id).first()
    
    @staticmethod
    def get_lid_by_phone(db: Session, phone: str) -> Optional[Lid]:
        """Найти лида по номеру телефона"""
        return db.query(Lid).filter(Lid.phone == phone).first()
    
    @staticmethod
    def get_lid_by_email(db: Session, email: str) -> Optional[Lid]:
        """Найти лида по email"""
        return db.query(Lid).filter(Lid.email == email).first()
    
    @staticmethod
    def get_lid(db: Session, lid_id: int) -> Optional[Lid]:
        """Получить лида по ID"""
        return db.query(Lid).filter(Lid.id == lid_id).first()
    
    @staticmethod
    def get_or_create_lid(db: Session, external_id: str, phone: Optional[str] = None, 
                         email: Optional[str] = None, name: Optional[str] = None) -> Lid:
        """Получить существующего лида или создать нового"""
        # Приоритет поиска: external_id → phone → email
        if external_id:
            existing_lid = LidService.get_lid_by_external_id(db, external_id)
            if existing_lid:
                return existing_lid
        
        if phone:
            existing_lid = LidService.get_lid_by_phone(db, phone)
            if existing_lid:
                return existing_lid
        
        if email:
            existing_lid = LidService.get_lid_by_email(db, email)
            if existing_lid:
                return existing_lid
        
        # Если ничего не найдено, создаём нового лида
        new_lid = LidService.create_lid(db, LidCreate(
            external_id=external_id,
            phone=phone,
            email=email,
            name=name
        ))
        return new_lid