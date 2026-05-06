from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    openai_api_key: str
    internal_api_key: str
    openai_model: str = "gpt-4o"

    class Config:
        env_file = ".env"


settings = Settings()
