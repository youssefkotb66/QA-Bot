from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    APP_NAME: str
    APP_VERSION: str

    HF_TOKEN: str

    FILE_ALLOWED_EXTENSIONS: list

    FILE_MAX_SIZE: int

    FILE_CHUNK_SIZE: int = 100

    class Config:
        env_file = ".env"


def get_settings():
    return Settings()