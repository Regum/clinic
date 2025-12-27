# Импорт необходимых модулей и классов
from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field, EmailStr
from .base import PyObjectId, MongoBaseModel

# Временной интервал приёма — в формате HH:MM (24-часовой)
class ScheduleSlot(BaseModel):
    start: str = Field(pattern=r"^([01]?[0-9]|2[0-3]):[0-5][0-9]$")
    end: str = Field(pattern=r"^([01]?[0-9]|2[0-3]):[0-5][0-9]$")

# Базовая модель врача
class DoctorBase(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=50)
    last_name: str = Field(..., min_length=1, max_length=50)
    middle_name: Optional[str] = Field(None, max_length=50)
    specialization: str = Field(..., min_length=2, max_length=100)
    qualification: Optional[str] = Field(None, max_length=100)
    experience_years: int = Field(..., ge=0, le=70)
    department_id: Optional[PyObjectId] = None
    email: EmailStr
    phone: str = Field(..., pattern=r"^\+7\s\d{3}\s\d{3}-\d{2}-\d{2}$")
    schedule: Dict[str, ScheduleSlot] = Field(
        default_factory=dict,
        description="Ключи: monday, tuesday, ..., sunday"
    )
    is_active: bool = True

# Модель для создания врача
class DoctorCreate(DoctorBase):
    pass

# Модель для частичного обновления врача
class DoctorUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    middle_name: Optional[str] = None
    specialization: Optional[str] = None
    qualification: Optional[str] = None
    experience_years: Optional[int] = None
    department_id: Optional[PyObjectId] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    schedule: Optional[Dict[str, ScheduleSlot]] = None
    is_active: Optional[bool] = None

# Полная модель врача
class Doctor(MongoBaseModel, DoctorBase):
    pass