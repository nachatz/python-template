# Repo-wide markdown and yaml (README, docs, configs, workflows).

set working-directory := ".."

fmt:
    uv run mdformat .
    yamlfmt

check:
    uv run mdformat --check .
    yamlfmt -lint
