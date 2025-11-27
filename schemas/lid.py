from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class LidCreate(BaseModel):
    external_id: str
    email: Optional[str] = None
    phone: Optional[str] = None
    name: Optional[str] = None

class LidResponse(BaseModel):
    id: int
    external_id: str
    email: Optional[str]
    phone: Optional[str]
    name: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True