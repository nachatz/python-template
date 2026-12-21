from dataclasses import dataclass
from dataclasses import field
from typing import Any

import pytest
import requests

from project_template.models import PostModel

__all__ = ["post_api"]


@dataclass
class FakeResponse:
    payload: dict[str, Any]

    def json(self) -> dict[str, Any]:
        return self.payload


@dataclass
class PostApi:
    """Stands in for `requests.get`: answers every call with `post` and records each `(url, timeout)`."""

    post: PostModel
    calls: list[tuple[str, float]] = field(default_factory=list)

    def get(self, url: str, timeout: float) -> FakeResponse:
        self.calls.append((url, timeout))
        return FakeResponse(self.post.model_dump(by_alias=True))


@pytest.fixture
def post_api(monkeypatch: pytest.MonkeyPatch, post: PostModel) -> PostApi:
    api = PostApi(post)
    monkeypatch.setattr(requests, requests.get.__name__, api.get)
    return api
