# Entry points

Read this before adding or changing a script in `cmd/`. The rules in [code.md](code.md) apply too.

- **One script per command.** `cmd/` is not a package: don't add an `__init__.py`, since it would shadow the standard
  library's `cmd` module.

- **Every script has the same shape:** an `async def main()` run by `asyncio.run` under a `__main__` guard. Blocking
  calls go through `asyncio.to_thread`.

  ```python
  import asyncio

  from project_template.engine import Serializer


  async def main() -> None:
      post = await asyncio.to_thread(Serializer.make_request)
      Serializer.pretty_print(post=post)


  if __name__ == "__main__":
      asyncio.run(main())
  ```

- **Scripts stay thin.** Logic belongs in `project_template/`, where it's tested. The script only wires it together.

- **Add a recipe for it** in [`justfiles/cmd.just`](../../justfiles/cmd.just)
  (`PYTHONPATH=. uv run python cmd/<script>.py`), and list it in the README's Development section.
