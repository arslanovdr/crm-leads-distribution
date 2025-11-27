from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.connection import get_db
from database.models import Contact, Operator
from sqlalchemy import func

router = APIRouter(prefix="/stats", tags=["statistics"])

@router.get("/distribution")
def get_distribution_stats(db: Session = Depends(get_db)):
    """Получить статистику распределения контактов"""
    total = db.query(Contact).count()
    active = db.query(Contact).filter(Contact.status == "active").count()
    pending = db.query(Contact).filter(Contact.status == "pending").count()
    closed = db.query(Contact).filter(Contact.status == "closed").count()
    
    return {
        "total_contacts": total,
        "active": active,
        "pending": pending,
        "closed": closed
    }

@router.get("/operators/load")
def get_operators_load(db: Session = Depends(get_db)):
    """Получить текущую нагрузку всех операторов"""
    operators = db.query(Operator).all()
    
    result = []
    for op in operators:
        result.append({
            "operator_id": op.id,
            "name": op.name,
            "current_load": op.current_load(),
            "max_load": op.max_load,
            "load_percentage": (op.current_load() / op.max_load * 100) if op.max_load > 0 else 0,
            "is_active": op.is_active
        })
    
    return result