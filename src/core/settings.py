from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    debug: bool = Field(default=False, alias="DEBUG")
    swagger_title: str = Field(default="Clash Getter", alias="SWAGGER_TITLE")
    workers: int = Field(default=1, alias="WORKERS")
    cors_allowed_origins_raw: str = Field(
        default="http://localhost:3000",
        alias="CORS_ALLOWED_ORIGINS",
    )

    model_config = SettingsConfigDict(populate_by_name=True)

    @property
    def cors_allowed_origins(self) -> list[str]:
        return [
            origin.strip()
            for origin in self.cors_allowed_origins_raw.split(",")
            if origin.strip()
        ]


settings = Settings()
