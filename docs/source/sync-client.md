# Sync Client

The synchronous client is `TornAPIWrapper`.

## Create a client

```python
from TornAPIWrapper import TornAPIWrapper

torn = TornAPIWrapper("YOUR_API_KEY")
```

## Configure request timeouts

You can pass a single timeout value or a `(connect, read)` tuple.

```python
from TornAPIWrapper import TornAPIWrapper

torn = TornAPIWrapper("YOUR_API_KEY", request_timeout=15)
```

```python
from TornAPIWrapper import TornAPIWrapper

torn = TornAPIWrapper("YOUR_API_KEY", request_timeout=(5, 20))
```

## Access endpoint groups

The client exposes endpoint groups as attributes:

- `user`
- `faction`
- `company`
- `market`
- `forum`
- `racing`
- `property`
- `key`
- `torn`

Example:

```python
from TornAPIWrapper import TornAPIWrapper

torn = TornAPIWrapper("YOUR_API_KEY")

basic_info = torn.user.get_basic()
key_info = torn.key.get_info()
market = torn.market.get_itemmarket(item_id=27, limit=10)
```

## Raw request behavior

Each endpoint method eventually calls `TornAPIWrapper.request()`, which:

- sends an authenticated request to Torn API v2
- returns parsed JSON for standard endpoints
- returns raw text for text-response endpoints
- raises a mapped error when Torn returns an API error code

## Typical usage pattern

```python
from TornAPIWrapper import TornAPIWrapper, InvalidKey, RateLimit

try:
    torn = TornAPIWrapper("YOUR_API_KEY")
    data = torn.user.get_profile(user_id=2561334)
except InvalidKey:
    print("The API key is invalid.")
except RateLimit:
    print("Rate limit reached. Try again later.")
```
