from pydantic import Field
from pydantic_settings import BaseSettings
from pydantic_settings import SettingsConfigDict


class SerializerSettings(BaseSettings):
    """Where the serializer fetches posts from: `SERIALIZER_*`."""

    model_config = SettingsConfigDict(env_prefix="SERIALIZER_")

    api_url: str = "https://jsonplaceholder.typicode.com/posts/1"
    timeout_s: float = Field(default=15.0, gt=0)


class Settings(BaseSettings):
    """Every setting the project reads, one nested group per environment prefix."""

    serializer: SerializerSettings = Field(default_factory=SerializerSettings)


settings = Settings()
