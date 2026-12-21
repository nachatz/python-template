# project-template

A starting point for Python projects: [uv](https://docs.astral.sh/uv/) for dependencies, [just](https://just.systems/)
for commands, [ruff](https://docs.astral.sh/ruff/) for formatting and linting, [mypy](https://mypy-lang.org/) in strict
mode, [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) for configuration, and pytest
with 100% coverage, all run the same way locally and in CI.

&#160;

______________________________________________________________________

## Quick start

```bash
./setup.sh                 # mise installs the pinned Python, uv, just and yamlfmt, then `just sync`
just run                   # the example entry point: cmd/fetch_post.py
just validate              # format check + mypy --strict + pytest with 100% coverage
```

Without [mise](https://mise.jdx.dev/), install Python 3.15, uv, just and yamlfmt yourself, then run `uv sync`.

To start a new project from the template:

1. Rename `project_template/` and the `name` in [`pyproject.toml`](pyproject.toml).
2. Replace the example code (`common/config.py`, `engine/`, `models/`, `cmd/fetch_post.py`) and its tests, factories and
   fixtures.
3. Change the owner in [`.github/CODEOWNERS`](.github/CODEOWNERS) and the author in `pyproject.toml` to yours.
4. Add dependencies with `uv add <package> --bounds exact`, and dev tools with `uv add --dev <package> --bounds exact`.

&#160;

______________________________________________________________________

## Layout

```
project_template/        the package: run as an app (package = false), imported from the repo root
├── common/
│   └── config.py        Settings: one nested pydantic-settings group per env prefix · `settings`, the shared instance
├── engine/
│   └── serializer.py    Serializer: fetch a post, update it, print it as JSON (example code)
└── models/
    └── post.py          PostModel: snake_case fields read from the API's camelCase keys (example code)
cmd/                     entry points, one script each: async def main() under if __name__ == "__main__"
└── fetch_post.py        fetch, update and print a post (`just run`)
tests/
├── conftest.py          re-exports every fixture module in fixtures/
├── fixtures/            shared fixtures, one module per package module they serve
│   ├── common/config.py clean_env (no settings variables from the shell) · settings (reset, restored after each test)
│   ├── engine/serializer.py  post_api: requests.get replaced by a recording fake, no network
│   └── models/post.py   post: built by PostModelFactory
└── unit/                mirrors project_template/
    └── project_template/
        ├── factories/   polyfactory factories, next to models/: factories/post.py builds models/post.py
        ├── common/ · engine/ · models/
docs/
├── standards/           the rules for working here, one file per task, indexed by AGENTS.md
└── adrs/ · sops/ · pmrs/  decisions, procedures and post-mortems, each from its folder's template.md
AGENTS.md                what every contributor and coding agent reads first; CLAUDE.md imports it
justfile                 the commands below; justfiles/ holds one module per part (app, cmd, repo)
.github/
├── actions/setup/       mise (pinned tools) and a .venv cache keyed on uv.lock
├── workflows/           fmt.yml · mypy.yml · test.yml · repo_*.yml (labeler, stale PRs, PR titles, renovate)
├── labeler.yml          PR labels from changed paths
└── renovate.json        dependency updates
pyproject.toml           PEP 621 metadata, exact pins, the dev dependency group
mise.toml                pinned Python, uv, just and yamlfmt
ruff.toml · mypy.ini · pytest.ini · .coveragerc · .mdformat.toml · .yamlfmt.yml
```

&#160;

______________________________________________________________________

## Configuration

Settings are environment variables, one prefix per group, read by [`common/config.py`](project_template/common/config.py)
into `settings`, which every module imports.

| variable | default | what |
| --- | --- | --- |
| `SERIALIZER_API_URL` | `https://jsonplaceholder.typicode.com/posts/1` | where the serializer fetches the post |
| `SERIALIZER_TIMEOUT_S` | `15.0` | request timeout in seconds, above 0 |

To add a group, write a `BaseSettings` class with its own `env_prefix` and add it as a field of `Settings`. The tests'
`clean_env` fixture picks up the new prefix from `Settings` on its own.

&#160;

______________________________________________________________________

## Development

```bash
just sync       # uv sync: runtime and dev dependencies
just run        # cmd/fetch_post.py: fetch a post, update it, print it
just fmt        # format and lint with ruff, mdformat and yamlfmt
just check      # what the fmt workflow runs: format and lint checks, no changes
just mypy       # mypy --strict over the package, cmd/ and tests
just test       # pytest
just cov        # pytest with coverage, fails under 100%
just validate   # check + mypy + cov
just --list --list-submodules   # every recipe, including the per-part ones
```

Each part has its own justfile in [`justfiles/`](justfiles/) (`app` for `project_template/` and `tests/`, `cmd` for the
entry points in `cmd/`, `repo` for markdown and yaml), and the root `justfile` delegates to them. Run one part on its
own with e.g. `just app test`.

PR titles follow [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `chore:`, ...), checked in
CI.

&#160;

______________________________________________________________________

## Conventions

The full standards for changing this repo, for people and coding agents, start at [`AGENTS.md`](AGENTS.md), which
points to the file in [`docs/standards/`](docs/standards/) for each kind of task.

| rule | example |
| --- | --- |
| Tests use plain pytest: `monkeypatch` and small typed fakes, never `MagicMock` or `mocker` | `post_api` in [`tests/fixtures/engine/serializer.py`](tests/fixtures/engine/serializer.py) |
| Derive names instead of hardcoding them: `.__name__`, `model_fields`, `model_config` | `monkeypatch.setattr(requests, requests.get.__name__, fake)` · tests parametrized over `PostModel.model_fields` |
| Build test models with factories, never by hand | [`PostModelFactory`](tests/unit/project_template/factories/post.py) |
| Fixtures live in `tests/fixtures/`, one module per package module, re-exported by `conftest.py` | `tests/fixtures/models/post.py` serves `models/post.py` |
| Classmethods, not staticmethods | [`Serializer`](project_template/engine/serializer.py) |
| snake_case fields; aliases for other key styles come from an alias generator | `PostModel`: `to_camel` maps `user_id` to `userId` |
| Entry points are `async def main()` run by `asyncio.run` under `if __name__ == "__main__":`; blocking calls go through `asyncio.to_thread` | [`cmd/fetch_post.py`](cmd/fetch_post.py) |
| Docstrings only on public reusable pieces or code that isn't obvious from its name; no module docstrings | the settings classes, the `settings` fixture |

&#160;

______________________________________________________________________

## Design decisions

| decision | why | where |
| --- | --- | --- |
| Every dependency pinned exactly, plus `uv.lock` | the same versions locally, in CI and in production; Renovate bumps them | [`pyproject.toml`](pyproject.toml), [`.github/renovate.json`](.github/renovate.json) |
| Tool versions pinned in `mise.toml` | CI installs the same Python, uv, just and yamlfmt through the same file | [`mise.toml`](mise.toml), [`.github/actions/setup/`](.github/actions/setup/) |
| CI runs the just recipes, one workflow per check | a green `just validate` locally means a green CI; each check shows and reruns on its own | [`.github/workflows/`](.github/workflows/) |
| mypy `strict`, 100% coverage | untyped or untested code fails the build instead of piling up | [`mypy.ini`](mypy.ini), [`.coveragerc`](.coveragerc) |
| No `print()` (ruff `T20`) | output goes through logging or an explicit stream | [`ruff.toml`](ruff.toml) |
| Settings from environment variables, one shared `settings` | one place to read configuration; tests reset it per test | [`common/config.py`](project_template/common/config.py), [`tests/fixtures/common/config.py`](tests/fixtures/common/config.py) |
| LF line endings everywhere | mdformat and yamlfmt require LF, whatever `core.autocrlf` says | [`.gitattributes`](.gitattributes) |
| Actions pinned to commit SHAs | a moved tag can't change what CI runs | [`.github/workflows/`](.github/workflows/) |

&#160;

______________________________________________________________________

## License

[Apache 2.0](LICENSE).
