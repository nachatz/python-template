import sys

import requests

from project_template.common.config import settings
from project_template.models import PostModel


class Serializer:
    """A class for serializing API responses to pydantic models, from the API in `settings.serializer`."""

    @classmethod
    def update_post(cls, *, post: PostModel) -> None:
        """
        Update the 'body' attribute of a PostModel object.

        Args:
            post (PostModel): The PostModel object to update.
        """

        post.body = "~ Seg Fault ~"

    @classmethod
    def make_request(cls) -> PostModel:
        """Makes an HTTP GET request to an API and create a PostModel object from the response.

        Returns:
            PostModel: A PostModel object created from the API response.
        """

        return PostModel(**requests.get(settings.serializer.api_url, timeout=settings.serializer.timeout_s).json())

    @classmethod
    def pretty_print(cls, *, post: PostModel) -> None:
        """Pretty-print the attributes of a PostModel object.

        Args:
            post (PostModel): The PostModel object to pretty-print.
        """

        sys.stdout.write(post.model_dump_json(indent=4) + "\n")
