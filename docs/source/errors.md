# Errors

TornAPIWrapper converts Torn API error codes into Python exceptions so callers
can handle failures explicitly.

## Error model

There are two main layers:

- `WrapperError` for wrapper-specific failures
- `APIError` for Torn API error responses

All Torn API error classes derive from `APIError`, so you can catch a specific
error or a broader category depending on your needs.

## Example: handling a specific error

```python
from TornAPIWrapper import InvalidKey, TornAPIWrapper

try:
    torn = TornAPIWrapper("YOUR_API_KEY")
    torn.key.get_info()
except InvalidKey:
    print("The API key is invalid.")
```

## Example: handling broader API failures

```python
from TornAPIWrapper import APIError, TornAPIWrapper

try:
    torn = TornAPIWrapper("YOUR_API_KEY")
    torn.user.get_profile(user_id=2561334)
except APIError as exc:
    print(f"Torn API failed with code {exc.code}: {exc}")
```

## Common API errors

- `InvalidKey`
- `RateLimit`
- `PermissionDenied`
- `KeyInactive`
- `TemporaryFailure`

## When to catch `UnhandledAPIError`

Catch `UnhandledAPIError` when you want to guard against Torn adding or
returning an API error code that the wrapper has not mapped yet.

```python
from TornAPIWrapper import TornAPIWrapper, UnhandledAPIError

try:
    torn = TornAPIWrapper("YOUR_API_KEY")
    torn.torn.get_timestamp()
except UnhandledAPIError:
    print("The API returned an unmapped error code.")
```

## Reference

The complete exception tree is available in the generated API reference under
the `errors` module.
