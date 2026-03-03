from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    debug: bool = True
    hostname: str = "localhost"
    log_level: str = "INFO"
    log_files_path: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


def create_config() -> Config:
    return Config()
