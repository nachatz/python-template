import pytest

from project_template.models import PostModel
from tests.unit.project_template.factories.post import PostModelFactory

__all__ = ["post"]


@pytest.fixture
def post() -> PostModel:
    return PostModelFactory.build()
