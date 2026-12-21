# CI

Read this before changing anything in `.github/`.

- **One workflow per check** in [`.github/workflows/`](../../.github/workflows/). Each runs a just recipe after
  `./.github/actions/setup`, which installs the tools from `mise.toml` and caches `.venv`.
- **CI runs just recipes, never raw commands,** so a green `just validate` locally means a green CI.
- **Pin every action to a full commit SHA,** with a `# vN` comment.
- **Request the least permissions:** `contents: read` unless a job needs more.
- **Keep [`.github/labeler.yml`](../../.github/labeler.yml) in step** when you add a top-level folder or config file.
