# Async Client

The asynchronous client is `TornAPIWrapperAsync`.

## Create a client

Use the async client when your application already runs on `asyncio`.

```python
from TornAPIWrapper import TornAPIWrapperAsync

client = TornAPIWrapperAsync("YOUR_API_KEY")
```

## Preferred usage

`TornAPIWrapperAsync` supports async context management, which is the safest
way to ensure the underlying `aiohttp` session is closed.

```python
import asyncio

from TornAPIWrapper import TornAPIWrapperAsync


async def main() -> None:
    async with TornAPIWrapperAsync("YOUR_API_KEY") as torn:
        profile = await torn.user.get_profile(user_id=2561334)
        print(profile)


asyncio.run(main())
```

## Manual cleanup

If you do not use `async with`, call `close()` yourself.

```python
import asyncio

from TornAPIWrapper import TornAPIWrapperAsync


async def main() -> None:
    torn = TornAPIWrapperAsync("YOUR_API_KEY")
    try:
        profile = await torn.user.get_profile(user_id=2561334)
        print(profile)
    finally:
        await torn.close()


asyncio.run(main())
```

## Configure timeouts

You can pass either a single total timeout or a `(connect, read)` tuple.

```python
from TornAPIWrapper import TornAPIWrapperAsync

torn = TornAPIWrapperAsync("YOUR_API_KEY", request_timeout=15)
```

```python
from TornAPIWrapper import TornAPIWrapperAsync

torn = TornAPIWrapperAsync("YOUR_API_KEY", request_timeout=(5, 20))
```
