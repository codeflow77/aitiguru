from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    # Database (используется приложением)
    DB_DB_NAME: str = Field("aitiguru", env="DB_DB_NAME")
    DB_USERNAME: str = Field("aitiguru", env="DB_USERNAME")
    DB_PASSWORD: str = Field("aitiguru", env="DB_PASSWORD")
    DB_HOST: str = Field("db", env="DB_HOST")
    DB_PORT: int = Field(5432, env="DB_PORT")

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()


class DbConnectionSettings(BaseSettings):
    DBMS: str = Field("postgresql", env="DBMS")
    DRIVER: str = Field("asyncpg", env="DB_DRIVER")
    HOST: str = Field("db", env="DB_HOST")
    PORT: int = Field(5432, env="DB_PORT")
    USERNAME: str = Field("aitiguru", env="DB_USERNAME")
    PASSWORD: str = Field("aitiguru", env="DB_PASSWORD")
    DB_NAME: str = Field("aitiguru", env="DB_DB_NAME")

    class Config:
        env_file = ".env"
        extra = "ignore"

