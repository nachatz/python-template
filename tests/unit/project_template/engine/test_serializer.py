import json

import pytest
from pytest_mock import MockerFixture

from project_template.common.config import settings
from project_template.engine import Serializer
from project_template.models import PostModel


class TestUpdatePost:
    def test_replaces_the_body(self, post: PostModel) -> None:
        Serializer.update_post(post=post)
        assert post.body == "~ Seg Fault ~"


class TestMakeRequest:
    def test_builds_a_post_from_the_response(self, mocker: MockerFixture, post: PostModel) -> None:
        get = mocker.patch("project_template.engine.serializer.requests.get")
        get.return_value.json.return_value = post.model_dump()

        assert Serializer.make_request() == post
        get.assert_called_once_with(settings.serializer.api_url, timeout=settings.serializer.timeout_s)


class TestPrettyPrint:
    def test_writes_indented_json(self, capsys: pytest.CaptureFixture[str], post: PostModel) -> None:
        Serializer.pretty_print(post=post)
        assert capsys.readouterr().out == json.dumps(post.model_dump(), indent=4) + "\n"
