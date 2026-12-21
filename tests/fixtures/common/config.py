import os

import pytest
from pydantic_settings import BaseSettings

from project_template.common import config
from project_template.common.config import Settings

__all__ = ["clean_env", "settings"]

ENV_PREFIXES = tuple(
    prefix
    for group in (field.annotation for field in Settings.model_fields.values())
    if isinstance(group, type) and issubclass(group, BaseSettings)
    if (prefix := group.model_config.get("env_prefix", ""))
)


@pytest.fixture
def clean_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in list(os.environ):
        if name.upper().startswith(ENV_PREFIXES):
            monkeypatch.delenv(name)


@pytest.fixture
def settings(clean_env: None, monkeypatch: pytest.MonkeyPatch) -> Settings:
    """The shared `settings` every module imports, reset to its defaults. Assign groups freely
    (`settings.serializer = SerializerSettings(...)`): they're put back after the test."""
    defaults = Settings()
    for name in Settings.model_fields:
        monkeypatch.setattr(config.settings, name, getattr(defaults, name))
    return config.settings
