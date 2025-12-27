# Импорт необходимых модулей и классов
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from .base import PyObjectId, MongoBaseModel

# Временной интервал приёма (начало и окончание в формате HH:MM).
class TimeSlot(BaseModel):
    start: str
    end: str

# Базовая модель расписания врача на конкретную дату.
class ScheduleBase(BaseModel):
    doctor_id: PyObjectId
    date: datetime
    available_slots: list[TimeSlot]
    blocked_reason: Optional[str] = None

# Модель для создания записи расписания
class ScheduleCreate(ScheduleBase):
    pass

# Полная модель расписания
class Schedule(MongoBaseModel, ScheduleBase):
    pass