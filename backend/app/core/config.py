from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=(".env", "../.env"), env_file_encoding="utf-8")

    app_name: str = "AI Influencer Agent Backend"
    environment: str = "local"
    api_prefix: str = "/api/v1"

    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/ai_influencer"
    redis_url: str = "redis://localhost:6379/0"

    jwt_secret: str = "change-me"
    token_encryption_key: str = "change-me"

    s3_endpoint_url: str | None = None
    s3_bucket: str = "ai-influencer-media"
    s3_region: str = "us-east-1"
    s3_access_key_id: str | None = None
    s3_secret_access_key: str | None = None
    public_media_base_url: str | None = None

    instagram_client_id: str | None = None
    instagram_client_secret: str | None = None
    instagram_redirect_uri: str | None = None

    buffer_api_url: str = "https://api.buffer.com"
    buffer_api_key: str | None = None

    openai_api_key: str | None = None
    anthropic_api_key: str | None = None


settings = Settings()
