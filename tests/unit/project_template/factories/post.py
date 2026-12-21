from polyfactory.factories.pydantic_factory import ModelFactory

from project_template.models import PostModel


class PostModelFactory(ModelFactory[PostModel]):
    pass
