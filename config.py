from pydantic import Field, PostgresDsn
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: PostgresDsn = Field(..., env="DATABASE_URL")
    DATABASE_POOL_MIN_SIZE: int = Field(1, env="DATABASE_POOL_MIN_SIZE")
    DATABASE_POOL_MAX_SIZE: int = Field(10, env="DATABASE_POOL_MAX_SIZE")

    class Config:
        env_file = ".env.example"
        env_file_encoding = "utf-8"


settings = Settings()
