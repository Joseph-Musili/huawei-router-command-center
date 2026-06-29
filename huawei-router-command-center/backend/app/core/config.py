from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    database_url: str = "postgresql+psycopg://huawei:change-me@localhost:5432/huawei_router"
    secret_key: str = "development-only-change-me"
    access_token_expire_minutes: int = 60
    credential_encryption_key: str = ""
    cors_origins: str = "http://localhost:5173,http://localhost:8080"
    router_request_timeout_seconds: int = 10
    metrics_retention_days: int = 90
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    @property
    def cors_origin_list(self): return [x.strip() for x in self.cors_origins.split(",") if x.strip()]
settings = Settings()
