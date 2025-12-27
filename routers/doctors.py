# Импорт необходимых модулей и классов
from fastapi import APIRouter, HTTPException, Request
from typing import List
from models import Doctor, DoctorCreate, DoctorUpdate
from routers.utils import get_document_or_404, validate_object_id
from datetime import datetime, timezone

# Создаём маршрутизатор для эндпоинтов "Врачи".
router = APIRouter(prefix="/doctors", tags=["Врачи"])


# Получение списка врачей
@router.get("/", response_model=List[Doctor], summary="Список врачей")
async def list_doctors(request: Request, active_only: bool = True):
    db = request.app.state.db
    filter_query = {"is_active": True} if active_only else {}
    cursor = db.doctors.find(filter_query)
    return await cursor.to_list(length=100)

# Создание нового врача
@router.post("/", response_model=Doctor, status_code=201, summary="Создать врача")
async def create_doctor(request: Request, doctor: DoctorCreate):
    db = request.app.state.db
    doctor_data = doctor.model_dump()
    now = datetime.now(timezone.utc)
    doctor_data.update({
        "created_at": now,
        "updated_at": now,
        "is_active": doctor_data.get("is_active", True),
    })
    result = await db.doctors.insert_one(doctor_data)
    return await db.doctors.find_one({"_id": result.inserted_id})

# Получение врача по `_id`
@router.get("/{id}", response_model=Doctor, summary="Получить врача")
async def get_doctor(request: Request, id: str):
    db = request.app.state.db
    return await get_document_or_404(db.doctors, id)

# Обновление данных врача
@router.put("/{id}", response_model=Doctor, summary="Обновить врача")
async def update_doctor(request: Request, id: str, doctor: DoctorUpdate):
    db = request.app.state.db
    oid = validate_object_id(id)
    update_data = doctor.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No update data provided")
    update_data["updated_at"] = datetime.now(timezone.utc)
    result = await db.doctors.update_one({"_id": oid}, {"$set": update_data})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return await get_document_or_404(db.doctors, id)

# удаление врача из коллекции
@router.delete("/{id}", status_code=204, summary="Удалить врача")
async def delete_doctor(request: Request, id: str):
    db = request.app.state.db
    oid = validate_object_id(id)
    result = await db.doctors.delete_one({"_id": oid})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Doctor not found")



# Экспорт роутера
__all__ = ["router"]