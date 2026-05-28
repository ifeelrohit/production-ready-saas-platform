from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "VyaparAI CRM"
    environment: str = "development"
    api_prefix: str = "/api/v1"
    secret_key: str = "dev-secret-change-me"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 1440
    mongodb_uri: str = "mongodb://localhost:27017"
    mongodb_db: str = "vyaparai_crm"
    frontend_url: str = "http://localhost:5173"

    msg91_auth_key: str = ""
    msg91_otp_template_id: str = ""
    msg91_sender_id: str = "VYPAI"

    whatsapp_provider: str = "gupshup"
    gupshup_api_key: str = ""
    gupshup_app_name: str = "vyaparai"
    aisensy_api_key: str = ""

    razorpay_key_id: str = ""
    razorpay_key_secret: str = ""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    return Settings()
