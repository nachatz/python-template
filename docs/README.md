# Docs

[`standards/`](standards/) holds the rules for working in this repo, one file per kind of task, indexed by
[`AGENTS.md`](../AGENTS.md).

The rest are records: three kinds of document, each in its own folder, each numbered in the order it was written.
Start a new one by copying the folder's `template.md` to the next free number.

| folder | what it records | written when |
| --- | --- | --- |
| [`adrs/`](adrs/) | architecture decision records: a decision, why, and what it costs | a design choice is made |
| [`sops/`](sops/) | standard operating procedures: steps anyone can follow | a task is done more than once |
| [`pmrs/`](pmrs/) | post-mortem reports: what broke, why, and what changed | something went wrong |

Style: one sentence per line, no line over 100 characters, no em-dashes.
Prefer tables and code to paragraphs.
Every number comes from a command anyone can rerun, on a named machine, never from memory.

## Architecture decision records

| # | decision | status |
| ---: | --- | --- |

## Standard operating procedures

| # | procedure |
| ---: | --- |

## Post-mortem reports

| # | incident | severity |
| ---: | --- | --- |
