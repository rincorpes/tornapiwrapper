# Filters and Parameters

TornAPIWrapper methods use Python-friendly argument names and convert them into
the query parameters expected by the Torn API.

## How parameter mapping works

Internally, the wrapper builds request params by:

- ignoring `None` values
- converting lists into comma-separated strings
- converting `timestamp` integers into strings
- converting `striptags` booleans into lowercase Torn-friendly values
- renaming Python arguments like `from_` or `user_id` to the API parameter
  names Torn expects

That conversion is handled by the parameter builder utilities in
`TornAPIWrapper.params`.

## Example: simple endpoint call

```python
from TornAPIWrapper import TornAPIWrapper

torn = TornAPIWrapper("YOUR_API_KEY")
data = torn.user.get_reports(
    report_category="stats",
    limit=20,
    offset=0,
)
```

The wrapper translates those method arguments into Torn API query params before
sending the request.

## Example: list-based filters

Some endpoints accept multiple filters. In Python, you pass them as a list.

```python
from TornAPIWrapper import TornAPIWrapper

torn = TornAPIWrapper("YOUR_API_KEY")
data = torn.faction.get_search(
    filters=["respectLessOrEqual20000", "membersGreater10"],
    limit=5,
)
```

The wrapper turns the list into a comma-separated value for the outgoing
request.

## Example: renamed parameters

Some Python parameter names are intentionally clearer than Torn's raw query
keys:

- `from_` becomes `from`
- `user_id` becomes `id`
- `report_category` becomes `cat`
- `attack_filters` becomes `filters`

This keeps the Python API readable without losing compatibility with Torn's
HTTP interface.

```python
from TornAPIWrapper import TornAPIWrapper

torn = TornAPIWrapper("YOUR_API_KEY")
data = torn.user.get_attacks(
    attack_filters=["incoming"],
    from_=1700000000,
    to=1700003600,
    limit=25,
)
```

## Guidance

- Prefer the wrapper method signatures over hand-building param dictionaries.
- Use the official Torn API docs when you need to know which filters or values
  are valid for a specific endpoint.
- If you are unsure whether an endpoint supports a filter, check that endpoint's
  method signature and docstring in the generated API reference.
