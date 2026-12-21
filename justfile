mod app "justfiles/app.just"
mod repo "justfiles/repo.just"

sync:
    uv sync

fmt: app::fmt repo::fmt

check: app::check repo::check

mypy: app::mypy

test: app::test

# Coverage runs the whole suite at once, since fail_under = 100 applies to everything.
cov:
    uv run pytest --cov --cov-report=term-missing

validate: check mypy cov
