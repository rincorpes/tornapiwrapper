# Getting Started

TornAPIWrapper is a Python client for the Torn City API v2. It offers
synchronous and asynchronous clients, organized endpoint groups, parameter
type hints, and built-in API error translation.

## Install

```bash
pip install tornapiwrapper
```

## Prerequisites

- Create an API key in Torn.
- Make sure the key has access to the endpoint you want to call.
- Read the official Torn API docs for endpoint-specific permissions and limits.

Official references:

- [Torn API v2](https://www.torn.com/swagger.php)
- [Torn API v1 reference](https://www.torn.com/api.html)

## Your first request

```python
from TornAPIWrapper import TornAPIWrapper

torn = TornAPIWrapper("YOUR_API_KEY")
data = torn.user.get_basic()

print(data)
```

## Choose a client

- Use the sync client when you are writing scripts, CLIs, or server code that already works in a synchronous flow.
- Use the async client when you are integrating with asyncio applications or
need to coordinate multiple requests without blocking the event loop.

## Where to go next

- [Sync Client](sync-client.md)
- [Async Client](async-client.md)
- [Filters and Parameters](filters.md)
- [Errors](errors.md)
