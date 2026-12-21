mod app "justfiles/app.just"
mod cmd "justfiles/cmd.just"
mod repo "justfiles/repo.just"

sync:
    uv sync

# Run the example entry point: fetch a post, update it and print it.
run: cmd::fetch-post

fmt: app::fmt cmd::fmt repo::fmt

check: app::check cmd::check repo::check

mypy: app::mypy cmd::mypy

test: app::test

# Coverage runs the whole suite at once, since fail_under = 100 applies to everything.
cov:
    uv run pytest --cov --cov-report=term-missing

validate: check mypy cov
