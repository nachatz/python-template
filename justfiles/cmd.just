# The entry points in cmd/: thin scripts over project_template/, each an `async def main()` run by
# `asyncio.run(main())` under `if __name__ == "__main__":`. They aren't a package, since the standard library has a
# `cmd` module; PYTHONPATH puts the repo root on the path so they can import the rest.

set working-directory := ".."

paths := "cmd"

# Fetch a post from the example API, update it and print it.
fetch-post:
    PYTHONPATH=. uv run python cmd/fetch_post.py

fmt:
    uv run ruff format {{ paths }}
    uv run ruff check --fix {{ paths }}

check:
    uv run ruff format --check {{ paths }}
    uv run ruff check {{ paths }}

mypy:
    PYTHONPATH=. uv run mypy {{ paths }}
