# Tooling

Read this before adding a dependency, a tool, a config file or a just recipe.

- **uv only.** Add packages with `uv add <package> --bounds exact` and dev tools with
  `uv add --dev <package> --bounds exact`. Never use pip, Poetry or `requirements.txt`. Commit `uv.lock`.
- **Pin exactly.** Every dependency is `==`. Don't add a runtime dependency the code doesn't import.
- **Python 3.15.** The version lives in two places, `requires-python` in [`pyproject.toml`](../../pyproject.toml) and
  [`mise.toml`](../../mise.toml). Change them together.
- **Tool versions live in `mise.toml`.** CI installs from the same file.
- **Each tool has its own config file:** [`ruff.toml`](../../ruff.toml), [`mypy.ini`](../../mypy.ini),
  [`pytest.ini`](../../pytest.ini), [`.coveragerc`](../../.coveragerc). Don't move tool config into `pyproject.toml`.
- **Every command is a just recipe.** Put it in the module for its part of the repo
  ([`justfiles/`](../../justfiles/)`app.just`, `cmd.just` or `repo.just`, each with `set working-directory := ".."`),
  and expose it from the root [`justfile`](../../justfile) if it's common. CI runs recipes, never raw commands.
