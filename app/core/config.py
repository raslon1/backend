from pydantic import PostgresDsn
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    DB_USER: str
    DB_PASSWORD: str
    DB_HOST: str
    DB_NAME: str
    DB_PORT: int = 5432
    # API
    api_key: str = "api_key"
    api_key_header: str = "X-API-Key"
    
    # Application
    app_name: str = "REST API приложение для справочника организаций"
    app_version: str = "1.0.0"
    debug: bool = False

    def get_db_url(self) -> str:
        dns = PostgresDsn.build(
            scheme="postgresql",
            username=self.DB_USER,
            password=self.DB_PASSWORD,
            host=self.DB_HOST,
            path=self.DB_NAME,
            port=self.DB_PORT
        )
        return str(dns)

    class Config:
        env_file = ".env"


settings = Settings() 