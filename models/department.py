# Импорт необходимых модулей и классов
from pydantic import BaseModel, Field
from typing import Optional
from models.base import MongoBaseModel

# Базовая модель отделения
class DepartmentBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    floor: int = Field(..., ge=0, le=100)
    room: str = Field(..., min_length=1, max_length=20)

# Модель для создания отделения
class DepartmentCreate(DepartmentBase):
    pass

# Модель для обновления отделения
class DepartmentUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    floor: Optional[int] = None
    room: Optional[str] = None

# Полная модель отделения
class Department(MongoBaseModel, DepartmentBase):
    pass