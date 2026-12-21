import pytest
from pydantic import ValidationError

from project_template.models import PostModel
from tests.unit.project_template.factories.post import PostModelFactory


class TestPostModel:
    def test_reads_the_api_payload(self) -> None:
        post = PostModelFactory.build()
        assert PostModel.model_validate(post.model_dump(by_alias=True)) == post

    def test_reads_field_names_too(self) -> None:
        post = PostModelFactory.build()
        assert PostModel.model_validate(post.model_dump()) == post

    @pytest.mark.parametrize("alias", [field.alias for field in PostModel.model_fields.values()])
    def test_rejects_a_missing_field(self, alias: str) -> None:
        data = PostModelFactory.build().model_dump(by_alias=True)
        del data[alias]
        with pytest.raises(ValidationError, match=alias):
            PostModel.model_validate(data)
