# Code

Read this before adding or changing Python code.

## Layout

- **The package is `project_template/` at the repo root.** There's no `src/`. Imports are absolute:
  `from project_template.engine import Serializer`.
- **Entry points go in `cmd/`** (see [entrypoints.md](entrypoints.md)).
- **Configuration lives in `project_template/common/config.py`.**
- **Tests mirror the package** (see [tests.md](tests.md)).

## Style

- **Type everything.** mypy runs in `strict` mode. Don't add a `# type: ignore` without a comment saying why.
- **No `print()`** (ruff `T20`). Use logging, or `sys.stdout.write` for output that is the point of the command.
- **One import per line,** sorted by ruff. Lines are at most 120 characters.
- **Classmethods, not staticmethods.**
- **Derive names instead of hardcoding them.** Use `.__name__`, `Model.model_fields` and `Model.model_config`, never a
  string that repeats a name defined somewhere else.
- **Docstrings only where they add something:** on public reusable pieces (shared classes, fixtures, helpers) or on
  behaviour that isn't obvious from the name and the body. No module docstrings, and no `Args:` or `Returns:` blocks
  that restate the signature. Comments explain why, not what.

## Pydantic models

- **snake_case fields.** For any other key style, use an alias generator rather than per-field alias strings:

  ```python
  class PostModel(BaseModel):
      model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True, validate_by_alias=True)

      user_id: int
  ```

- **Use pydantic's own methods:** `Model.model_validate(data)` instead of `Model(**data)`, and
  `model.model_dump_json(indent=4)` instead of `json.dumps(model.model_dump())`.

## Configuration

Never hardcode configuration (URLs, timeouts, limits, credentials). Add a field to a settings group and read it
through the shared `settings` object:

```python
class SerializerSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SERIALIZER_")

    api_url: str = "https://jsonplaceholder.typicode.com/posts/1"


class Settings(BaseSettings):
    serializer: SerializerSettings = Field(default_factory=SerializerSettings)
```

A new group is a `BaseSettings` class with its own `env_prefix`, added as a field of `Settings`. Document its
variables in the README's Configuration table.
