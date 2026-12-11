from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = (
        "postgresql+psycopg://helpdesk:helpdesk@localhost:5432/helpdesk"
    )

    test_database_url: str = (
        "postgresql+psycopg://helpdesk:helpdesk@localhost:5432/helpdesk_test"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()