import pytest
from pydantic import ValidationError

from project_template.models import PostModel
from tests.unit.project_template.factories.post import PostModelFactory


class TestPostModel:
    def test_reads_the_api_field_names(self) -> None:
        data = PostModelFactory.build().model_dump()
        post = PostModel.model_validate(data)
        assert (post.userId, post.id) == (data["userId"], data["id"])

    def test_rejects_a_missing_field(self) -> None:
        data = PostModelFactory.build().model_dump()
        del data["body"]
        with pytest.raises(ValidationError):
            PostModel.model_validate(data)
