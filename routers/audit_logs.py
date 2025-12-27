# Импорт необходимых модулей и классов
from fastapi import APIRouter, HTTPException, Request
from typing import List
from models import AuditLog, AuditLogCreate
from routers.utils import validate_object_id

# Создаём маршрутизатор для эндпоинтов аудита.
router = APIRouter(prefix="/audit-logs", tags=["Аудит"])

# Получение списка записей аудита
@router.get("/", response_model=List[AuditLog], summary="Список логов аудита")
async def list_audit_logs(request: Request, user_id: str = None, action: str = None):
    db = request.app.state.db
    query = {}
    if user_id:
        query["user_id"] = validate_object_id(user_id)
    if action:
        query["action"] = action
    cursor = db.audit_logs.find(query)
    return await cursor.to_list(length=100)

# Внутренний эндпоинт для добавления новой записи в журнал аудита.
@router.post("/", response_model=AuditLog, status_code=201, summary="Добавить запись в аудит (внутреннее)")
async def create_audit_log(request: Request, log: AuditLogCreate):
    db = request.app.state.db
    result = await db.audit_logs.insert_one(log.model_dump())
    inserted_log = await db.audit_logs.find_one({"_id": result.inserted_id})
    if not inserted_log:
        raise HTTPException(status_code=500, detail="Failed to retrieve inserted log")
    return inserted_log


# Экспорт роутера
__all__ = ["router"]