from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ContactCreate(BaseModel):
    lid_external_id: str  # На входе - внешний ID лида
    source_id: int
    message: Optional[str] = None

class ContactResponse(BaseModel):
    id: int
    lid_id: int
    source_id: int
    operator_id: Optional[int]
    status: str
    message: Optional[str]
    created_at: datetime
    closed_at: Optional[datetime]
    
    class Config:
        from_attributes = True