from sqlalchemy.orm import Session
from database.models import Contact, Lid, Source, Operator
from schemas.contact import ContactCreate, ContactResponse
from typing import Optional, List
from datetime import datetime

class ContactService:
    @staticmethod
    def create_contact(db: Session, contact_data: ContactCreate, operator_id: Optional[int] = None) -> Contact:
        """Создать новое обращение"""
        db_contact = Contact(
            lid_id=contact_data.lid_external_id,  # Заполняем позже
            source_id=contact_data.source_id,
            operator_id=operator_id,
            message=contact_data.message,
            status="active" if operator_id else "pending"  # Если оператор найден, статус active
        )
        db.add(db_contact)
        db.commit()
        db.refresh(db_contact)
        return db_contact
    
    @staticmethod
    def get_contact(db: Session, contact_id: int) -> Optional[Contact]:
        """Получить обращение по ID"""
        return db.query(Contact).filter(Contact.id == contact_id).first()
    
    @staticmethod
    def get_contacts_by_lid(db: Session, lid_id: int) -> List[Contact]:
        """Получить все обращения лида"""
        return db.query(Contact).filter(Contact.lid_id == lid_id).all()
    
    @staticmethod
    def get_contacts_by_operator(db: Session, operator_id: int, only_active: bool = True) -> List[Contact]:
        """Получить обращения оператора (опционально - только активные)"""
        query = db.query(Contact).filter(Contact.operator_id == operator_id)
        if only_active:
            query = query.filter(Contact.status == "active")
        return query.all()
    
    @staticmethod
    def close_contact(db: Session, contact_id: int) -> Optional[Contact]:
        """Закрыть обращение"""
        db_contact = ContactService.get_contact(db, contact_id)
        if not db_contact:
            return None
        
        db_contact.status = "closed"
        db_contact.closed_at = datetime.utcnow()
        db.commit()
        db.refresh(db_contact)
        return db_contact
    
    @staticmethod
    def get_distribution_stats(db: Session) -> dict:
        """Получить статистику распределения обращений"""
        total_contacts = db.query(Contact).count()
        active_contacts = db.query(Contact).filter(Contact.status == "active").count()
        pending_contacts = db.query(Contact).filter(Contact.status == "pending").count()
        closed_contacts = db.query(Contact).filter(Contact.status == "closed").count()
        
        return {
            "total": total_contacts,
            "active": active_contacts,
            "pending": pending_contacts,
            "closed": closed_contacts
        }