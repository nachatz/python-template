import pytest
from pydantic import ValidationError

from project_template.models import PostModel
from tests.unit.project_template.factories.post import PostModelFactory


class TestPostModel:
    def test_round_trips_the_api_payload(self) -> None:
        data = PostModelFactory.build().model_dump()
        assert PostModel.model_validate(data).model_dump() == data

    @pytest.mark.parametrize("name", PostModel.model_fields)
    def test_rejects_a_missing_field(self, name: str) -> None:
        data = PostModelFactory.build().model_dump()
        del data[name]
        with pytest.raises(ValidationError, match=name):
            PostModel.model_validate(data)
