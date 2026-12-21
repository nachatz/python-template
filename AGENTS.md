# AGENTS.md

The standards for anyone changing this repo, person or agent.
[`README.md`](README.md) says what the project is; this file says how to work in it.
When a rule and your habits disagree, the rule wins.

&#160;

______________________________________________________________________

## Read the standards for your task

The detailed rules live in [`docs/standards/`](docs/standards/), one file per kind of task.
Before you start, read every file whose row matches what you're about to do, and follow it.

| when you're | read |
| --- | --- |
| adding or changing Python code in `project_template/` | [`docs/standards/code.md`](docs/standards/code.md) |
| adding or changing a script in `cmd/` | [`docs/standards/entrypoints.md`](docs/standards/entrypoints.md) and [`code.md`](docs/standards/code.md) |
| writing or changing tests, fixtures or factories | [`docs/standards/tests.md`](docs/standards/tests.md) |
| adding a dependency, a tool, a config file or a just recipe | [`docs/standards/tooling.md`](docs/standards/tooling.md) |
| changing anything in `.github/` | [`docs/standards/ci.md`](docs/standards/ci.md) |
| committing or opening a pull request | [`docs/standards/git.md`](docs/standards/git.md) |
| changing the README, `docs/` or any markdown | [`docs/standards/docs.md`](docs/standards/docs.md) |

&#160;

______________________________________________________________________

## Always

These apply to every task, whether or not you've read the files above.

- **`just validate` passes before you call it done:** ruff format and lint, mdformat, yamlfmt, mypy `strict`, and
  pytest with 100% coverage. `just fmt` fixes formatting.
- **Every file ends with a newline and uses LF line endings.**
- **The README matches the code** after your change.
- **uv for dependencies, pinned exactly.** Never pip, Poetry or `requirements.txt`.
- **No hardcoded configuration or names:** settings go in `project_template/common/config.py`, and names come from
  `.__name__`, `model_fields` or `model_config`.
- **Tests use plain pytest:** `monkeypatch` and typed fakes, never `MagicMock` or `mocker`.
- **No AI attribution** in commits or PR descriptions.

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
