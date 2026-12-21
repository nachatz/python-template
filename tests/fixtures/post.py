import pytest

from project_template.models import PostModel

__all__ = ["post"]


@pytest.fixture
def post() -> PostModel:
    return PostModel(
        userId=1, id=2, title="Testing Code", body="Testing code can be very beneficial, if done properly!"
    )
