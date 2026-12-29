from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Alumnx AI Copilot"
    database_url: str = "sqlite:///./alumnx.db"
    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.0-flash"
    alumnx_mcp_url: str = ""
    allowed_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
    max_upload_mb: int = 8
    model_input_cost_per_million: float = 0.0
    model_output_cost_per_million: float = 0.0
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
