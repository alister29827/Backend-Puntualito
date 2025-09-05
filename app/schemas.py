from typing import Optional
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class UserBase(BaseModel):
    username: str
    code: str
    full_name: str

class UserCreate(BaseModel):
    username: str
    code: str
    password: str
    full_name: str

class UserOut(UserBase):
    id: int
    class Config:
        from_attributes = True

class AttendanceBase(BaseModel):
    type: str
    note: Optional[str] = None

class AttendanceCreate(AttendanceBase):
    timestamp: datetime


class AdjustmentCreate(BaseModel):
    user_code: str
    fecha: str  # YYYY-MM-DD
    minutos: int
    motivo: Optional[str] = None

class AdjustmentOut(AdjustmentCreate):
    id: int
    class Config:
        orm_mode = True
