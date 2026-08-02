install:
	uv sync --all-extras --dev

run:
	uv run python examples/main.py

fmt:
	uv run black src tests

mypy:
	uv run mypy src tests

check: fmt mypy
	uv run prospector --profile prospector.yaml

validate: check
	uv run coverage run --source=src -m pytest && \
	uv run coverage report -m 
