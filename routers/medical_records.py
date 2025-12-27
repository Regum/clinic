# Импорт необходимых модулей и классов
from fastapi import APIRouter, HTTPException, Request
from typing import List
from models import MedicalRecord, MedicalRecordCreate, MedicalRecordUpdate
from routers.utils import get_document_or_404, validate_object_id



# Создаём маршрутизатор для эндпоинтов "Медицинские карты".
router = APIRouter(prefix="/medical-records", tags=["Медицинские карты"])

# Получение списка медицинских карт.
@router.get("/", response_model=List[MedicalRecord], summary="Список медкарт")
async def list_medical_records(request: Request, patient_id: str = None):
    db = request.app.state.db
    query = {}
    if patient_id:
        query["patient_id"] = validate_object_id(patient_id)
    cursor = db.medical_records.find(query)
    return await cursor.to_list(length=100)

# Создание новой медицинской карты.
@router.post("/", response_model=MedicalRecord, status_code=201, summary="Создать медкарту")
async def create_medical_record(request: Request, record: MedicalRecordCreate):
    db = request.app.state.db
    result = await db.medical_records.insert_one(record.model_dump())
    return await db.medical_records.find_one({"_id": result.inserted_id})

# Получение медкарты по `_id`.
@router.get("/{id}", response_model=MedicalRecord, summary="Получить медкарту")
async def get_medical_record(request: Request, id: str):
    return await get_document_or_404(request.app.state.db.medical_records, id)

# Обновление данных медкарты
@router.put("/{id}", response_model=MedicalRecord, summary="Обновить медкарту")
async def update_medical_record(request: Request, id: str, record: MedicalRecordUpdate):
    db = request.app.state.db
    oid = validate_object_id(id)
    update_data = record.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No update data provided")
    result = await db.medical_records.update_one({"_id": oid}, {"$set": update_data})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Medical record not found")
    return await get_document_or_404(db.medical_records, id)

# удаление медкарты.
@router.delete("/{id}", status_code=204, summary="Удалить медкарту")
async def delete_medical_record(request: Request, id: str):
    db = request.app.state.db
    oid = validate_object_id(id)
    result = await db.medical_records.delete_one({"_id": oid})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Medical record not found")


# Экспорт роутера
__all__ = ["router"]