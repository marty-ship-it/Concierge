from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    database_url: str = "postgresql://user:password@localhost:5432/concierge"
    use_mock_db: bool = True
    jwt_secret: str = "dev-secret-key"
    cors_origins: str = "http://localhost:3000"
    slack_webhook_url: str = ""
    environment: str = "development"

    # Duplicate detection window in hours
    duplicate_window_hours: int = 4

    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.cors_origins.split(",")]

    class Config:
        env_file = ".env"


settings = Settings()
