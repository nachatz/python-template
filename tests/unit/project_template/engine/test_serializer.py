from unittest.mock import MagicMock

import pytest

from project_template.common.config import SerializerSettings
from project_template.common.config import Settings
from project_template.engine import Serializer
from project_template.models import PostModel


class TestUpdatePost:
    def test_replaces_the_body(self, post: PostModel) -> None:
        Serializer.update_post(post=post)
        assert post.body == "~ Seg Fault ~"


class TestMakeRequest:
    def test_builds_a_post_from_the_response(self, post_api: MagicMock, post: PostModel) -> None:
        assert Serializer.make_request() == post

    def test_calls_the_configured_api(self, post_api: MagicMock, settings: Settings) -> None:
        settings.serializer = SerializerSettings(api_url="https://example.com/posts/7", timeout_s=2.5)

        Serializer.make_request()

        post_api.assert_called_once_with("https://example.com/posts/7", timeout=2.5)


class TestPrettyPrint:
    def test_writes_indented_json(self, capsys: pytest.CaptureFixture[str], post: PostModel) -> None:
        Serializer.pretty_print(post=post)

        out = capsys.readouterr().out
        assert out.startswith('{\n    "userId": ')
        assert out.endswith("}\n")
        assert PostModel.model_validate_json(out) == post
