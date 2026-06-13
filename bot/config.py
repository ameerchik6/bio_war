from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List


class Settings(BaseSettings):
    BOT_TOKEN: str
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "biowars"
    DB_USER: str = "biowars"
    DB_PASSWORD: str = "biowars_secret"
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    ADMIN_IDS: List[int] = Field(default_factory=list)
    COMMAND_PREFIX: str = "!"

    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    @property
    def SYNC_DATABASE_URL(self) -> str:
        return f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
