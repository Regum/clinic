# Импорт необходимых модулей и классов
from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field
from .base import PyObjectId, MongoBaseModel

# структура записи аудита
class AuditLogBase(BaseModel):
    user_id: Optional[PyObjectId] = None
    action: str = Field(..., min_length=3, max_length=50)  # e.g. "create_patient", "cancel_appointment"
    resource_type: str = Field(..., min_length=3, max_length=50)  # e.g. "patient", "user"
    resource_id: Optional[PyObjectId] = None
    details: Optional[Dict[str, Any]] = None
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None

# Модель для создания записи аудита
class AuditLogCreate(AuditLogBase):
    pass

# Полная модель аудит-записи — для хранения в MongoDB и чтения.
class AuditLog(MongoBaseModel, AuditLogBase):
    pass