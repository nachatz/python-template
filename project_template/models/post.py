from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic.alias_generators import to_camel


class PostModel(BaseModel):
    """A post from the API: reads its camelCase keys (`userId`) into snake_case fields (`user_id`)."""

    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True, validate_by_alias=True)

    user_id: int
    id: int
    title: str
    body: str
