# Импорт необходимых модулей и классов
from motor.motor_asyncio import AsyncIOMotorClient
from config import settings

# Глобальный клиент
client: AsyncIOMotorClient = None

# Возвращает экземпляр базы данных MongoDB
async def get_db():
    global client
    if client is None:
        client = AsyncIOMotorClient(settings.mongo_connection_string)
    return client[settings.mongo_database]

# Создаёт и возвращает новый клиент MongoDB
def get_mongo_client():
    return AsyncIOMotorClient(settings.mongo_connection_string)