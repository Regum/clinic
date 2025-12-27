# Импорт необходимых модулей и классов
from fastapi import APIRouter, HTTPException, Request
from typing import List
from config import settings
from models import Appointment, AppointmentCreate, AppointmentUpdate
from routers.utils import get_document_or_404, validate_object_id


# Создаём маршрутизатор для эндпоинтов записей.
router = APIRouter(prefix="/appointments", tags=["Записи на приём"])

# Получение списка записей на приём
@router.get("/", response_model=List[Appointment], summary="Список записей")
async def list_appointments(request: Request, patient_id: str = None, doctor_id: str = None, status: str = None,):
    db = request.app.state.db
    query = {}
    if patient_id:
        query["patient_id"] = validate_object_id(patient_id)
    if doctor_id:
        query["doctor_id"] = validate_object_id(doctor_id)
    if status:
        query["status"] = status
    cursor = db.appointments.find(query)
    return await cursor.to_list(length=100)

# Создание новой записи на приём.
@router.post("/", response_model=Appointment, status_code=201, summary="Создать запись")
async def create_appointment(request: Request, appointment: AppointmentCreate):
    db = request.app.state.db
    exists = await db.appointments.find_one({
        "doctor_id": appointment.doctor_id,
        "appointment_date": appointment.appointment_date,
        "time_slot": appointment.time_slot
    })
    if exists:
        raise HTTPException(400, "Slot already booked")
    result = await db.appointments.insert_one(appointment.model_dump())
    return await db.appointments.find_one({"_id": result.inserted_id})

# Получение конкретной записи на приём по её ID.
@router.get("/{id}", response_model=Appointment, summary="Получить запись")
async def get_appointment(request: Request, id: str):
    return await get_document_or_404(settings.app.state.db.appointments, id)

# Обновление существующей записи на приём.
@router.put("/{id}", response_model=Appointment, summary="Обновить запись")
async def update_appointment(request: Request, id: str, appointment: AppointmentUpdate):
    db = request.app.state.db
    oid = validate_object_id(id)
    update_data = appointment.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(400, "No update data")
    await db.appointments.update_one({"_id": oid}, {"$set": update_data})
    return await get_document_or_404(db.appointments, id)

# Удаление записи на приём по её ID.
@router.delete("/{id}", status_code=204, summary="Удалить запись")
async def delete_appointment(request: Request, id: str):
    db = request.app.state.db
    oid = validate_object_id(id)
    result = await db.appointments.delete_one({"_id": oid})
    if result.deleted_count == 0:
        raise HTTPException(404, "Appointment not found")


# Экспорт роутера
__all__ = ["router"]