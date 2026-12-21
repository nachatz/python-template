import pytest
from pydantic import ValidationError

from project_template.models import PostModel


class TestPostModel:
    def test_reads_the_api_field_names(self) -> None:
        post = PostModel.model_validate({"userId": 1, "id": 2, "title": "t", "body": "b"})
        assert (post.userId, post.id) == (1, 2)

    def test_rejects_a_missing_field(self) -> None:
        with pytest.raises(ValidationError):
            PostModel.model_validate({"userId": 1, "id": 2, "title": "t"})
