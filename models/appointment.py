# Импорт необходимых модулей и классов
from datetime import datetime
from typing import Optional
from enum import Enum
from pydantic import BaseModel, Field
from .base import PyObjectId, MongoBaseModel


# Модель статус приема
class AppointmentStatus(str, Enum):
    scheduled = "scheduled"
    completed = "completed"
    cancelled = "cancelled"
    no_show = "no_show"

# Базовая модель приёма
class AppointmentBase(BaseModel):
    patient_id: PyObjectId
    doctor_id: PyObjectId
    appointment_date: datetime
    time_slot: str = Field(..., pattern=r"^([01]?[0-9]|2[0-3]):[0-5][0-9]$")
    status: AppointmentStatus = AppointmentStatus.scheduled
    notes: Optional[str] = Field(None, max_length=500)
    room: Optional[str] = Field(None, max_length=20)

# Модель для создания приёма
class AppointmentCreate(AppointmentBase):
    pass

# Модель для обновления приёма
class AppointmentUpdate(BaseModel):
    patient_id: Optional[PyObjectId] = None
    doctor_id: Optional[PyObjectId] = None
    appointment_date: Optional[datetime] = None
    time_slot: Optional[str] = None
    status: Optional[AppointmentStatus] = None
    notes: Optional[str] = None
    room: Optional[str] = None

# Полная модель приёма
class Appointment(MongoBaseModel, AppointmentBase):
    pass