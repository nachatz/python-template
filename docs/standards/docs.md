# Docs

Read this before changing the README, anything in `docs/`, or any markdown.

- **[`README.md`](../../README.md) is for people using the template.** Keep its Layout, Configuration, Development and
  Conventions sections accurate whenever you add a module, a setting or a command.
- **The standards live here, in `docs/standards/`,** one file per kind of task, indexed by
  [`AGENTS.md`](../../AGENTS.md). Add a new rule to the file for its task, and add a row to the index in `AGENTS.md`
  if you create a new file.
- **Record decisions, procedures and incidents in [`docs/`](../README.md)** by copying the folder's `template.md` to
  the next free number.
- **Markdown is formatted by mdformat and YAML by yamlfmt.** `just fmt` runs both. Use bullet lists rather than
  numbered ones where order doesn't matter.
