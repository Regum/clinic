# Импорт необходимых модулей и классов
from fastapi import HTTPException
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorCollection

# Преобразование строк
def validate_object_id(id_str: str) -> ObjectId:
    try:
        return ObjectId(id_str)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ObjectId")

# ПОиск документа по `_id`
async def get_document_or_404(collection: AsyncIOMotorCollection, id_str: str):
    oid = validate_object_id(id_str)
    doc = await collection.find_one({"_id": oid})
    if not doc:
        raise HTTPException(status_code=404, detail=f"Document with id {id_str} not found")
    return doc