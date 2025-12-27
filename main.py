# Импортируем необходимые модули и библиотеки
from fastapi import FastAPI
from contextlib import asynccontextmanager
from config import settings
from api.dependencies import get_mongo_client
# Импортируем роутеры (маршрутизаторы) для различных модулей приложения
from routers.departments import router as departments_router
from routers.doctors import router as doctors_router
from routers.patients import router as patients_router
from routers.users import router as users_router
from routers.appointments import router as appointments_router
from routers.medical_records import router as medical_records_router
from routers.audit_logs import router as audit_logs_router


# Определяем контекстный менеджер жизненного цикла приложения
@asynccontextmanager
async def lifespan(app):
    app.state.mongo_client = get_mongo_client()
    app.state.db = app.state.mongo_client[settings.mongo_database]
    yield
    app.state.mongo_client.close()


# Создаем экземпляр приложения FastAPI с настройками
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    lifespan=lifespan,
)

# Регистрируем все роутеры приложения с единым префиксом API
app.include_router(departments_router, prefix="/api/v1")
app.include_router(doctors_router, prefix="/api/v1")
app.include_router(patients_router, prefix="/api/v1")
app.include_router(users_router, prefix="/api/v1")
app.include_router(appointments_router, prefix="/api/v1")
app.include_router(medical_records_router, prefix="/api/v1")
app.include_router(audit_logs_router, prefix="/api/v1")


# Точка входа для запуска приложения напрямую (без использования ASGI-сервера извне)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )