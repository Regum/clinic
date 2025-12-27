# Импорт необходимых модулей и классов
from fastapi import APIRouter, HTTPException, Request
from typing import List
from models import Department, DepartmentCreate, DepartmentUpdate
from routers.utils import get_document_or_404, validate_object_id


# Создаём маршрутизатор для эндпоинтов "отделения".
router = APIRouter(prefix="/departments", tags=["Отделения"])

# Получение списка всех отделений.
@router.get("/", response_model=List[Department], summary="Список отделений")
async def list_departments(request: Request):
    db = request.app.state.db
    cursor = db.departments.find()
    return await cursor.to_list(length=100)

# Создание нового отделения.
@router.post("/", response_model=Department, status_code=201, summary="Создать отделение")
async def create_department(request: Request, dept: DepartmentCreate):
    db = request.app.state.db
    result = await db.departments.insert_one(dept.model_dump())
    new_doc = await db.departments.find_one({"_id": result.inserted_id})
    if not new_doc:
        raise HTTPException(status_code=500, detail="Failed to retrieve created department")
    return new_doc

# Получение отделения по идентификатору.
@router.get("/{id}", response_model=Department, summary="Получить отделение")
async def get_department(request: Request, id: str):
    db = request.app.state.db
    return await get_document_or_404(db.departments, id)

# Полное обновление отделения
@router.put("/{id}", response_model=Department, summary="Полное обновление отделения")
async def update_department(request: Request, id: str, dept: DepartmentUpdate):
    db = request.app.state.db
    oid = validate_object_id(id)
    update_data = dept.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No data provided for update")
    result = await db.departments.update_one({"_id": oid}, {"$set": update_data})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Department not found")
    return await db.departments.find_one({"_id": oid})

# Удаление отделения по идентификатору.
@router.delete("/{id}", status_code=204, summary="Удалить отделение")
async def delete_department(request: Request, id: str):
    db = request.app.state.db
    oid = validate_object_id(id)
    result = await db.departments.delete_one({"_id": oid})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Department not found")


# Экспорт роутера
__all__ = ["router"]