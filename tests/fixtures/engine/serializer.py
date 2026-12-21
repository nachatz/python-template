from unittest.mock import MagicMock

import pytest
from pytest_mock import MockerFixture

from project_template.models import PostModel

__all__ = ["post_api"]


@pytest.fixture
def post_api(mocker: MockerFixture, post: PostModel) -> MagicMock:
    """`requests.get` as the serializer calls it, answering with `post`: no test reaches the network."""
    get: MagicMock = mocker.patch("project_template.engine.serializer.requests.get")
    get.return_value.json.return_value = post.model_dump()
    return get
