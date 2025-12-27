# Импорт необходимых модулей и классов
from fastapi import APIRouter, HTTPException, Request
from typing import List
from models import Patient, PatientCreate, PatientUpdate
from routers.utils import get_document_or_404, validate_object_id

# Создаём маршрутизатор для эндпоинтов "Пациенты".
router = APIRouter(prefix="/patients", tags=["Пациенты"])

# Получение списка пациентов.
@router.get("/", response_model=List[Patient], summary="Список пациентов")
async def list_patients(request: Request):
    db = request.app.state.db
    cursor = db.patients.find()
    return await cursor.to_list(length=100)


# Создание нового пациента
@router.post("/", response_model=Patient, status_code=201, summary="Создать пациента")
async def create_patient(request: Request, patient: PatientCreate):
    db = request.app.state.db
    result = await db.patients.insert_one(patient.model_dump())
    return await db.patients.find_one({"_id": result.inserted_id})


# Поулчение пациента по id
@router.get("/{id}", response_model=Patient, summary="Получить пациента")
async def get_patient(request: Request, id: str):
    db = request.app.state.db
    return await get_document_or_404(db.patients, id)

# Обновление пациента по id
@router.put("/{id}", response_model=Patient, summary="Обновить пациента")
async def update_patient(request: Request, id: str, patient: PatientUpdate):
    db = request.app.state.db
    oid = validate_object_id(id)
    update_data = patient.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(400, "No update data")
    await db.patients.update_one({"_id": oid}, {"$set": update_data})
    return await get_document_or_404(db.patients, id)

# Удаление пациента
@router.delete("/{id}", status_code=204, summary="Удалить пациента")
async def delete_patient(request: Request, id: str):
    db = request.app.state.db
    oid = validate_object_id(id)
    result = await db.patients.delete_one({"_id": oid})
    if result.deleted_count == 0:
        raise HTTPException(404, "Patient not found")


# Экспорт роутера
__all__ = ["router"]