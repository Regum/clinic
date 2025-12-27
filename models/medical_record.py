# Импорт необходимых модулей и классов
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field
from .base import PyObjectId, MongoBaseModel

# Элемент диагноза — соответствует записи по МКБ-10
class DiagnosisItem(BaseModel):
    code: str = Field(..., min_length=3, max_length=20)  # e.g. "I10", "A00.1", "Z99.2"
    description: str = Field(..., max_length=200)

# Элемент назначения — лекарство, процедура или рекомендация.
class TreatmentItem(BaseModel):
    name: str = Field(..., max_length=200)
    dosage: Optional[str] = Field(None, max_length=100)
    duration_days: Optional[int] = None

# Базовая модель медкарты/эпикриза
class MedicalRecordBase(BaseModel):
    patient_id: PyObjectId
    doctor_id: PyObjectId
    visit_date: datetime
    complaints: Optional[str] = Field(None, max_length=1000)
    diagnosis: List[DiagnosisItem] = []
    treatment: List[TreatmentItem] = []
    recommendations: Optional[str] = Field(None, max_length=1000)
    next_visit: Optional[datetime] = None

# Модель для создания медкарты
class MedicalRecordCreate(MedicalRecordBase):
    pass

# Модель для обновления медкарты
class MedicalRecordUpdate(BaseModel):
    patient_id: Optional[PyObjectId] = None
    doctor_id: Optional[PyObjectId] = None
    visit_date: Optional[datetime] = None
    complaints: Optional[str] = None
    diagnosis: Optional[List[DiagnosisItem]] = None
    treatment: Optional[List[TreatmentItem]] = None
    recommendations: Optional[str] = None
    next_visit: Optional[datetime] = None

# Полная модель медкарты
class MedicalRecord(MongoBaseModel, MedicalRecordBase):
    pass