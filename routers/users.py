# Импорт необходимых модулей и классов
from fastapi import APIRouter, HTTPException, Request
from typing import List
from config import settings
from models import User, UserCreate, UserUpdate
from routers.utils import get_document_or_404, validate_object_id
import bcrypt


# Создаём маршрутизатор для эндпоинтов "Пользователи".
router = APIRouter(prefix="/users", tags=["Пользователи"])

# Хеширует пароль с использованием bcrypt
def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

# Получение списка пользователей.
@router.get("/", response_model=List[User], summary="Список пользователей")
async def list_users(request: Request, active_only: bool = True):
    db = request.app.state.db
    filter_query = {"is_active": True} if active_only else {}
    cursor = db.users.find(filter_query)
    return await cursor.to_list(length=100)

# Создание нового пациента
@router.post("/", response_model=User, status_code=201, summary="Создать пользователя")
async def create_user(request: Request, user: UserCreate):
    db = request.app.state.db
    if await db.users.find_one({"username": user.username}):
        raise HTTPException(400, "Username already taken")
    if await db.users.find_one({"email": user.email}):
        raise HTTPException(400, "Email already registered")
    user_dict = user.model_dump()
    user_dict["password_hash"] = hash_password(user.password)
    del user_dict["password"]
    result = await db.users.insert_one(user_dict)
    return await db.users.find_one({"_id": result.inserted_id})

# Получение пользователя по `id`
@router.get("/{id}", response_model=User, summary="Получить пользователя")
async def get_user(request: Request, id: str):
    return await get_document_or_404(settings.app.state.db.users, id)

# Обновление пользователя по `id`
@router.put("/{id}", response_model=User, summary="Обновить пользователя")
async def update_user(request: Request, id: str, user: UserUpdate):
    db = request.app.state.db
    oid = validate_object_id(id)
    update_data = user.model_dump(exclude_unset=True)
    if "password" in update_data:
        update_data["password_hash"] = hash_password(update_data.pop("password"))
    await db.users.update_one({"_id": oid}, {"$set": update_data})
    return await get_document_or_404(db.users, id)

# Удаление пользователяы
@router.delete("/{id}", status_code=204, summary="Удалить пользователя")
async def delete_user(request: Request, id: str):
    db = request.app.state.db
    oid = validate_object_id(id)
    result = await db.users.delete_one({"_id": oid})
    if result.deleted_count == 0:
        raise HTTPException(404, "User not found")


# Экспорт роутера
__all__ = ["router"]