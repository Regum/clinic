# Импорт необходимых модулей и классов
from typing import Optional, Literal
from pydantic import BaseModel, Field, EmailStr
from .base import PyObjectId, MongoBaseModel

# Допустимые роли пользователя в системе.
UserRole = Literal["admin", "doctor", "manager", "nurse"]


# Базовая модель пользователя
class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, pattern=r"^[a-zA-Z0-9_]+$")
    email: EmailStr
    first_name: str = Field(..., min_length=1, max_length=50)
    last_name: str = Field(..., min_length=1, max_length=50)
    role: UserRole
    is_active: bool = True

# Модель для создания пользователя
class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

# Модель для обновления пользователя.
class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None
    password: Optional[str] = None

# Модель пользователя в БД
class UserInDB(UserBase):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    password_hash: str

# Полная модель пользователя
class User(MongoBaseModel, UserBase):
    pass