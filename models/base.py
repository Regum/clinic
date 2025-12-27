# Импорт необходимых модулей и классов
from datetime import datetime
from typing import Any, Dict
from bson import ObjectId
from pydantic import BaseModel, Field
from pydantic_core import core_schema

# Расширение `bson.ObjectId` для полной совместимости с Pydantic
class PyObjectId(ObjectId):
    @classmethod
    def __get_pydantic_core_schema__(
            cls, _source_type: Any, _handler: Any
    ) -> core_schema.CoreSchema:
        return core_schema.json_or_python_schema(
            json_schema=core_schema.str_schema(),
            python_schema=core_schema.union_schema([
                core_schema.is_instance_schema(ObjectId),
                core_schema.str_schema(),
                core_schema.chain_schema([
                    core_schema.str_schema(),
                    core_schema.no_info_plain_validator_function(cls.validate),
                ])
            ]),
            serialization=core_schema.plain_serializer_function_ser_schema(
                lambda obj: str(obj), return_schema=core_schema.str_schema()
            )
        )
    @classmethod
    def __get_pydantic_json_schema__(
            cls, core_schema: Dict[str, Any], handler: Any
    ) -> Dict[str, Any]:
        json_schema = handler(core_schema)
        json_schema.update(type="string", format="objectid")
        return json_schema
    @classmethod
    def validate(cls, v):
        if isinstance(v, ObjectId):
            return v
        if isinstance(v, str) and ObjectId.is_valid(v):
            return ObjectId(v)
        raise ValueError("Invalid ObjectId")

# Базовый класс для всех моделей, хранящихся в MongoDB.
class MongoBaseModel(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime | None = None

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True