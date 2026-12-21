import sys

import requests

from project_template.common.config import settings
from project_template.models import PostModel


class Serializer:
    """A class for serializing API responses to pydantic models, from the API in `settings.serializer`."""

    @classmethod
    def update_post(cls, *, post: PostModel) -> None:
        post.body = "~ Seg Fault ~"

    @classmethod
    def make_request(cls) -> PostModel:
        return PostModel.model_validate(
            requests.get(settings.serializer.api_url, timeout=settings.serializer.timeout_s).json()
        )

    @classmethod
    def pretty_print(cls, *, post: PostModel) -> None:
        sys.stdout.write(post.model_dump_json(indent=4) + "\n")
