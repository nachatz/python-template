import json
import sys

import requests

from project_template.common.config import settings
from project_template.models import PostModel


class Serializer:
    """A class for serializing API responses to pydantic models, from the API in `settings.serializer`."""

    @staticmethod
    def update_post(*, post: PostModel) -> None:
        """
        Update the 'body' attribute of a PostModel object.

        Args:
            post (PostModel): The PostModel object to update.
        """

        post.body = "~ Seg Fault ~"

    @staticmethod
    def make_request() -> PostModel:
        """Makes an HTTP GET request to an API and create a PostModel object from the response.

        Returns:
            PostModel: A PostModel object created from the API response.
        """

        return PostModel(**requests.get(settings.serializer.api_url, timeout=settings.serializer.timeout_s).json())

    @staticmethod
    def pretty_print(*, post: PostModel) -> None:
        """Pretty-print the attributes of a PostModel object.

        Args:
            post (PostModel): The PostModel object to pretty-print.
        """

        sys.stdout.write(json.dumps(post.model_dump(), indent=4) + "\n")
