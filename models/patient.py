# Импорт необходимых модулей и классов
from datetime import date
from typing import Optional
from pydantic import BaseModel, Field, EmailStr, constr
from .base import PyObjectId, MongoBaseModel


# Валидация ФИО
NameStr = constr(pattern=r"^[А-ЯЁ][а-яё\-]*$", min_length=1, max_length=50)


# Базовая модель пациента
class PatientBase(BaseModel):
    first_name: NameStr
    last_name: NameStr
    middle_name: Optional[NameStr] = None
    date_of_birth: date
    gender: str = Field(..., pattern=r"^(М|Ж|м|ж)$")
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, pattern=r"^\+7\s\d{3}\s\d{3}-\d{2}-\d{2}$")
    address: Optional[str] = Field(None, max_length=300)
    policy_number: Optional[str] = Field(None, max_length=20)
    emergency_contact: Optional[str] = Field(None, max_length=200)
    @property
    def age(self) -> int:
        today = date.today()
        return today.year - self.date_of_birth.year - (
                (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )

# Модель для создания пациента
class PatientCreate(PatientBase):
    pass

# Модель для обновления пациента
class PatientUpdate(BaseModel):
    first_name: Optional[NameStr] = None
    last_name: Optional[NameStr] = None
    middle_name: Optional[NameStr] = None
    date_of_birth: Optional[date] = None
    gender: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    policy_number: Optional[str] = None
    emergency_contact: Optional[str] = None

# Полная модель пациента
class Patient(MongoBaseModel, PatientBase):
    pass