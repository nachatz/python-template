import os

import pytest

from project_template.common import config
from project_template.common.config import Settings

__all__ = ["clean_env", "settings"]

# One prefix per settings group in Settings: add a group's prefix here when you add the group.
ENV_PREFIXES = ("SERIALIZER_",)


@pytest.fixture
def clean_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """No settings variables from the shell running the tests: every group starts from its defaults."""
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
