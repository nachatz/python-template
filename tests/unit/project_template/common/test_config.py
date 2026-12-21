import pytest
from pydantic import ValidationError

from project_template.common.config import SerializerSettings
from project_template.common.config import Settings


class TestSettings:
    def test_defaults_without_environment_variables(self, clean_env: None) -> None:
        assert Settings().serializer == SerializerSettings()

    def test_reads_each_group_from_its_own_prefix(self, clean_env: None, monkeypatch: pytest.MonkeyPatch) -> None:
        expected = SerializerSettings(api_url="https://example.com/posts/7", timeout_s=2.5)
        prefix = SerializerSettings.model_config.get("env_prefix", "")
        for name, value in expected.model_dump().items():
            monkeypatch.setenv(f"{prefix}{name}".upper(), str(value))

        assert Settings().serializer == expected


class TestSerializerSettings:
    def test_rejects_a_timeout_that_isnt_positive(self) -> None:
        with pytest.raises(ValidationError, match="timeout_s"):
            SerializerSettings(timeout_s=0)
