from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from database.models import Contact
from schemas.contact import ContactCreate, ContactResponse
from services.contact_service import ContactService
from services.lid_service import LidService
from services.distribution import DistributionService
from services.source_service import SourceService

router = APIRouter(prefix="/contacts", tags=["contacts"])

@router.post("/create", response_model=ContactResponse)
def create_contact(
    contact_data: ContactCreate,
    db: Session = Depends(get_db)
):
    """
    ⭐ ГЛАВНЫЙ ENDPOINT: Создать новое обращение с автоматическим распределением.
    
    Логика:
    1. Получить или создать лида по external_id
    2. Проверить существование источника
    3. Распределить обращение между операторами
    4. Создать обращение и вернуть результат
    """
    
    # Шаг 1: Получить или создать лида
    lid = LidService.get_or_create_lid(
        db,
        external_id=contact_data.lid_external_id
    )
    
    # Шаг 2: Проверить источник
    source = SourceService.get_source(db, contact_data.source_id)
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")
    
    # Шаг 3: Распределить обращение
    operator_id = DistributionService.distribute_contact(db, contact_data.source_id)
    
    # Шаг 4: Создать обращение
    new_contact = Contact(
        lid_id=lid.id,
        source_id=contact_data.source_id,
        operator_id=operator_id,
        message=contact_data.message,
        status="active" if operator_id else "pending"
    )
    db.add(new_contact)
    db.commit()
    db.refresh(new_contact)
    
    return new_contact

@router.get("/{contact_id}", response_model=ContactResponse)
def get_contact(contact_id: int, db: Session = Depends(get_db)):
    """Получить контакт по ID"""
    contact = ContactService.get_contact(db, contact_id)
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    return contact

@router.get("/", response_model=list[ContactResponse])
def list_contacts(db: Session = Depends(get_db)):
    """Получить список всех контактов"""
    # TODO: Добавить пагинацию для production
    return db.query(Contact).all()

@router.post("/{contact_id}/close")
def close_contact(contact_id: int, db: Session = Depends(get_db)):
    """Закрыть контакт"""
    contact = ContactService.close_contact(db, contact_id)
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    return {"status": "closed", "contact_id": contact_id}