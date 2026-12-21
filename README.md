# project-template

A starting point for Python projects: [uv](https://docs.astral.sh/uv/) for dependencies, [just](https://just.systems/)
for commands, [ruff](https://docs.astral.sh/ruff/) for formatting and linting, [mypy](https://mypy-lang.org/) in strict
mode, and pytest with 100% coverage, all run the same way locally and in CI.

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
2. Replace the example code in `engine/`, `models/`, `common/config.py` and `cmd/fetch_post.py`, and its tests in `tests/unit/`.
3. Change the owner in [`.github/CODEOWNERS`](.github/CODEOWNERS) and the author in `pyproject.toml` to yours.
4. Add dependencies with `uv add <package> --bounds exact`, and dev tools with `uv add --dev <package> --bounds exact`.

&#160;

______________________________________________________________________

## Layout

```
project_template/        the package: run as an app (package = false), imported from the repo root
├── common/
│   └── config.py        pydantic settings: Settings() nests one group per env prefix (SerializerSettings: SERIALIZER_*)
├── engine/              Serializer: fetch a post, update it, print it (example code)
└── models/              PostModel: a pydantic model (example code)
tests/
├── conftest.py          re-exports every fixture module in fixtures/
├── fixtures/            shared fixtures, built from the factories
└── unit/                mirrors project_template/
    └── .../factories/   polyfactory factories, next to each models/ they build (factories/post.py → models/post.py)
cmd/                     entry points, one script each: async def main() under if __name__ == "__main__", run through just
docs/                    ADRs, SOPs and post-mortems, each from its folder's template.md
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
entry points in `cmd/`, `repo` for markdown and yaml), and the root `justfile` delegates to them. Run one part on its own with e.g. `just app test`.

PR titles follow [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `chore:`, ...), checked in
CI.

&#160;

______________________________________________________________________

## Design decisions

| decision | why | where |
| --- | --- | --- |
| Every dependency pinned exactly, plus `uv.lock` | the same versions locally, in CI and in production; Renovate bumps them | [`pyproject.toml`](pyproject.toml), [`.github/renovate.json`](.github/renovate.json) |
| Tool versions pinned in `mise.toml` | CI installs the same Python, uv, just and yamlfmt through the same file | [`mise.toml`](mise.toml), [`.github/actions/setup/`](.github/actions/setup/) |
| CI runs the just recipes | a green `just validate` locally means a green CI | [`.github/workflows/`](.github/workflows/) |
| mypy `strict`, 100% coverage | untyped or untested code fails the build instead of piling up | [`mypy.ini`](mypy.ini), [`.coveragerc`](.coveragerc) |
| No `print()` (ruff `T20`) | output goes through logging or an explicit stream | [`ruff.toml`](ruff.toml) |
| Actions pinned to commit SHAs | a moved tag can't change what CI runs | [`.github/workflows/`](.github/workflows/) |

&#160;

______________________________________________________________________

## License

[Apache 2.0](LICENSE).
