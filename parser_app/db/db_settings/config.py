import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "postgres"
    DB_HOST: str = "localhost"
    DB_PORT: int = 5502
    DB_NAME: str = "wikipedia"
    
    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    )

    def get_db_url(self):
        # return (f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}@"
        #         f"{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}")
        return 'postgresql+asyncpg://postgres:postgres@db:5432/wikipedia'

        
settings = Settings()