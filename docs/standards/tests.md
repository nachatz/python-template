# Tests

Read this before writing or changing tests, fixtures or factories.

## Where things go

- **Tests mirror the package:** `project_template/engine/serializer.py` is tested in
  `tests/unit/project_template/engine/test_serializer.py`.
- **Factories sit next to `models/` in the test tree,** in a module named after the model's module:
  `tests/unit/project_template/factories/post.py` holds `class PostModelFactory(ModelFactory[PostModel])`.
- **Shared fixtures go in `tests/fixtures/`,** in a path that mirrors the module they serve
  (`tests/fixtures/models/post.py` serves `models/post.py`). Each module lists its fixtures in `__all__`, and
  [`tests/conftest.py`](../../tests/conftest.py) star-imports it.

## How to write them

- **Plain pytest only.** Use `monkeypatch` with small typed fakes. Never use `unittest.mock`, `MagicMock`, pytest-mock
  (`mocker`) or `unittest.TestCase`.

- **Write fakes as dataclasses** that return canned data and record their calls. Patch through objects, never dotted
  strings:

  ```python
  monkeypatch.setattr(requests, requests.get.__name__, api.get)
  ```

- **Build models with polyfactory factories, never by hand.**

- **Tests never reach the network or read the shell's environment.**

  - Fake HTTP the way `post_api` does.
  - Read settings through the `settings` fixture. It resets settings to their defaults and restores them after the
    test.
  - Use `clean_env` before building `Settings()` from environment variables.

- **Group tests in `Test<Thing>` classes,** with names that state the behaviour (`test_rejects_a_missing_field`).
  Annotate every test `-> None`.

- **Parametrize over derived values** (`PostModel.model_fields`) rather than lists of literals.

- **Coverage stays at 100%** through tests, not exclusions. Don't add `# pragma: no cover` to reach it.
