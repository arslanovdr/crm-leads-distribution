from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class OperatorCreate(BaseModel):
    name: str
    max_load: int = 10
    is_active: bool = True

class OperatorUpdate(BaseModel):
    is_active: Optional[bool] = None
    max_load: Optional[int] = None

class OperatorResponse(BaseModel):
    id: int
    name: str
    is_active: bool
    max_load: int
    current_load: int  # Вычисляемое поле (текущая нагрузка)
    created_at: datetime
    
    class Config:
        from_attributes = True