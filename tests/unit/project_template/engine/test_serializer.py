import pytest

from project_template.common.config import SerializerSettings
from project_template.common.config import Settings
from project_template.engine import Serializer
from project_template.models import PostModel
from tests.fixtures.engine.serializer import PostApi


class TestUpdatePost:
    def test_replaces_the_body(self, post: PostModel) -> None:
        Serializer.update_post(post=post)
        assert post.body == "~ Seg Fault ~"


class TestMakeRequest:
    def test_builds_a_post_from_the_response(self, post_api: PostApi, post: PostModel) -> None:
        assert Serializer.make_request() == post

    def test_calls_the_configured_api(self, post_api: PostApi, settings: Settings) -> None:
        settings.serializer = SerializerSettings(api_url="https://example.com/posts/7", timeout_s=2.5)

        Serializer.make_request()

        assert post_api.calls == [("https://example.com/posts/7", 2.5)]


class TestPrettyPrint:
    def test_writes_indented_json(self, capsys: pytest.CaptureFixture[str], post: PostModel) -> None:
        Serializer.pretty_print(post=post)

        assert capsys.readouterr().out == post.model_dump_json(indent=4) + "\n"
