import asyncio

from project_template.engine import Serializer


async def main() -> None:
    # requests is blocking: run it in a thread so it doesn't block the event loop.
    post = await asyncio.to_thread(Serializer.make_request)
    Serializer.update_post(post=post)
    Serializer.pretty_print(post=post)


if __name__ == "__main__":
    asyncio.run(main())
