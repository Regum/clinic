# Импортируем необходимые модули для работы с настройками
from pydantic_settings import BaseSettings
from pydantic import Field
from enum import Enum


# Определяем перечисление для возможных окружений приложения
class Environment(str, Enum):
    DEVELOPMENT = "development"
    STAGING = "staging"
    PRODUCTION = "production"


# Основной класс для хранения настроек приложения
class Settings(BaseSettings):
    app_name: str = Field(default="Clinic API", description="Название приложения")
    app_version: str = Field(default="1.0.0", description="Версия приложения")
    environment: Environment  = Field(default=Environment.DEVELOPMENT, description="Окружение")
    debug: bool  = Field(default=True, description="Режим отладки")
    host: str  = Field(default="0.0.0.0", description="Хост FastAPI")
    port: str  = Field(default=8000, description="Порт FastAPI")
    secret_key: str  = Field(
        default="your-secret-key-for-jwt-change-this-in-production",
        description="Секретный ключ для JWT",
        min_length=32
    )
    algorithm: str  = Field(default="HS256", description="Алгоритм шифрования JWT")
    access_token_expire_minutes: int  = Field(default=30, description="Время жизни токена")
    mongo_host: str = Field(default="localhost", description="Хост MongoDB")
    mongo_port: str = Field(default=27017, description="Порт MongoDB")
    mongo_username: str = Field(default=None, description="Имя пользователя MongoDB")
    mongo_password: str = Field(default=None, description="Пароль MongoDB")
    mongo_database: str = Field(default="clinic", description="Имя базы данных")
    mongo_auth_source: str = Field(default="admin", description="База для аутентификации")
    mongo_patients_collection : str= Field(default="patients", description="Коллекция пациентов")
    mongo_doctors_collection: str = Field(default="doctors", description="Коллекция врачей")
    mongo_appointments_collection: str = Field(default="appointments", description="Коллекция записей")
    mongo_medical_records_collection: str = Field(default="medical_records", description="Коллекция медкарт")
    log_level: str = Field(default="INFO", description="Уровень логирования")

    # Свойство для получения строки подключения к MongoDB
    @property
    def mongo_connection_string(self):
        if self.mongo_username and self.mongo_password:
            return (
                f"mongodb://{self.mongo_username}:{self.mongo_password}"
                f"@{self.mongo_host}:{self.mongo_port}/"
                f"{self.mongo_database}?authSource={self.mongo_auth_source}"
            )
        return f"mongodb://{self.mongo_host}:{self.mongo_port}/{self.mongo_database}"
    @property
    def is_development(self):
        return self.environment == Environment.DEVELOPMENT
    @property
    def is_production(self):
        return self.environment == Environment.PRODUCTION

    # Конфигурация класса настроек
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

# Создаем глобальный экземпляр настроек
settings = Settings()