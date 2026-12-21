# AGENTS.md

The standards for anyone changing this repo, person or agent.
[`README.md`](README.md) says what the project is; this file says how to work in it.
When a rule here and your habits disagree, the rule wins.

&#160;

______________________________________________________________________

## Before you call it done

- `just validate` passes: ruff format and lint, mdformat, yamlfmt, mypy `strict`, and pytest with 100% coverage.
  `just fmt` fixes formatting.
- `just run` still works if you touched `cmd/`, `engine/`, `models/` or `common/`.
- Every file ends with a newline and uses LF line endings ([`.gitattributes`](.gitattributes) enforces LF).
- The README matches the code: update its Layout, Configuration and Conventions sections when you add a module, a
  setting or a command.

&#160;

______________________________________________________________________

## Commands

```bash
just sync       # install runtime and dev dependencies
just run        # the example entry point, cmd/fetch_post.py
just fmt        # format and fix lint
just check      # format and lint checks, no changes
just mypy       # mypy --strict
just test       # pytest
just cov        # pytest with coverage, fails under 100%
just validate   # check + mypy + cov: what CI runs
```

&#160;

______________________________________________________________________

## Tooling

- **uv only.** Add packages with `uv add <package> --bounds exact` and dev tools with
  `uv add --dev <package> --bounds exact`. Never use pip, Poetry or `requirements.txt`. Commit `uv.lock`.
- **Pin exactly.** Every dependency is `==`. Don't add a runtime dependency the code doesn't import.
- **Python 3.15.** The version lives in two places, `requires-python` in [`pyproject.toml`](pyproject.toml) and
  [`mise.toml`](mise.toml). Change them together.
- **Tool versions live in `mise.toml`.** CI installs from the same file.
- **Each tool has its own config file:** [`ruff.toml`](ruff.toml), [`mypy.ini`](mypy.ini), [`pytest.ini`](pytest.ini),
  [`.coveragerc`](.coveragerc). Don't move tool config into `pyproject.toml`.
- **Every command is a just recipe.** Put it in the module for its part of the repo
  ([`justfiles/`](justfiles/)`app.just`, `cmd.just` or `repo.just`, each with `set working-directory := ".."`), and
  expose it from the root [`justfile`](justfile) if it's common. CI runs recipes, never raw commands.

&#160;

______________________________________________________________________

## Layout

- **The package is `project_template/` at the repo root.** There's no `src/`. Imports are absolute:
  `from project_template.engine import Serializer`.
- **Entry points go in `cmd/`,** one script per command. `cmd/` is not a package: don't add an `__init__.py`, since
  it would shadow the standard library's `cmd` module.
- **Configuration lives in `project_template/common/config.py`.**
- **Tests mirror the package:** `project_template/engine/serializer.py` is tested in
  `tests/unit/project_template/engine/test_serializer.py`.

&#160;

______________________________________________________________________

## Code

- **Type everything.** mypy runs in `strict` mode. Don't add a `# type: ignore` without a comment saying why.

- **No `print()`** (ruff `T20`). Use logging, or `sys.stdout.write` for output that is the point of the command.

- **One import per line,** sorted by ruff. Lines are at most 120 characters.

- **Classmethods, not staticmethods.**

- **Pydantic models use snake_case fields.** For any other key style, use an alias generator rather than per-field
  alias strings:

  ```python
  class PostModel(BaseModel):
      model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True, validate_by_alias=True)

      user_id: int
  ```

- **Use pydantic's own methods:** `Model.model_validate(data)` instead of `Model(**data)`, and
  `model.model_dump_json(indent=4)` instead of `json.dumps(model.model_dump())`.

- **Never hardcode configuration** (URLs, timeouts, limits, credentials). Add a field to a settings group and read it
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

- **Derive names instead of hardcoding them.** Use `.__name__`, `Model.model_fields` and `Model.model_config`, never a
  string that repeats a name defined somewhere else.

- **Docstrings only where they add something:** on public reusable pieces (shared classes, fixtures, helpers) or on
  behaviour that isn't obvious from the name and the body. No module docstrings, and no `Args:` or `Returns:` blocks
  that restate the signature. Comments explain why, not what.

&#160;

______________________________________________________________________

## Entry points

Every script in `cmd/` has the same shape: an `async def main()` run by `asyncio.run` under a `__main__` guard. Blocking
calls go through `asyncio.to_thread`.

```python
import asyncio

from project_template.engine import Serializer


async def main() -> None:
    post = await asyncio.to_thread(Serializer.make_request)
    Serializer.pretty_print(post=post)


if __name__ == "__main__":
    asyncio.run(main())
```

Add a recipe for it in [`justfiles/cmd.just`](justfiles/cmd.just) (`PYTHONPATH=. uv run python cmd/<script>.py`).

&#160;

______________________________________________________________________

## Tests

- **Plain pytest only.** Use `monkeypatch` with small typed fakes. Never use `unittest.mock`, `MagicMock`, pytest-mock
  (`mocker`) or `unittest.TestCase`.

- **Write fakes as dataclasses** that return canned data and record their calls. Patch through objects, never dotted
  strings:

  ```python
  monkeypatch.setattr(requests, requests.get.__name__, api.get)
  ```

- **Build models with polyfactory factories, never by hand.** A factory lives next to `models/` in the test tree, in
  a module named after the model's module: `tests/unit/project_template/factories/post.py` holds
  `class PostModelFactory(ModelFactory[PostModel])`.

- **Shared fixtures go in `tests/fixtures/`,** in a path that mirrors the module they serve
  (`tests/fixtures/models/post.py` serves `models/post.py`). Each module lists its fixtures in `__all__`, and
  [`tests/conftest.py`](tests/conftest.py) star-imports it.

- **Tests never reach the network or read the shell's environment.**

  - Fake HTTP the way `post_api` does.
  - Read settings through the `settings` fixture. It resets settings to their defaults and restores them after the
    test.
  - Use `clean_env` before building `Settings()` from environment variables.

- **Group tests in `Test<Thing>` classes,** with names that state the behaviour (`test_rejects_a_missing_field`).
  Annotate every test `-> None`.

- **Parametrize over derived values** (`PostModel.model_fields`) rather than lists of literals.

- **Coverage stays at 100%** through tests, not exclusions. Don't add `# pragma: no cover` to reach it.

&#160;

______________________________________________________________________

## CI

- **One workflow per check** in [`.github/workflows/`](.github/workflows/). Each runs a just recipe after
  `./.github/actions/setup`.
- **Pin every action to a full commit SHA,** with a `# vN` comment.
- **Request the least permissions:** `contents: read` unless a job needs more.

&#160;

______________________________________________________________________

## Git

- **Commit messages and PR titles follow [Conventional Commits](https://www.conventionalcommits.org/)**: `feat:`,
  `fix:`, `refactor:`, `test:`, `docs:`, `chore:`, `ci:`, `build:`. PR titles are checked in CI.
- **One logical change per commit.**
- **No AI attribution in commits or PR descriptions:** no `Co-Authored-By` trailers, no "Generated with" lines.
- **Never commit** `.env` files, secrets or caches.

&#160;

______________________________________________________________________

## Docs

- [`README.md`](README.md) is for people using the template. Keep its Layout, Configuration, Development and
  Conventions sections accurate.
- Record decisions, procedures and incidents in [`docs/`](docs/) by copying the folder's `template.md` to the next free
  number.
- Markdown is formatted by mdformat and YAML by yamlfmt. `just fmt` runs both.
