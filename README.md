# REST API: Asteroid Monitoring Station

## Problem Statement
Use HTTP GET requests to retrieve asteroid records from the HackerRank mock API.

Base endpoint:

```text
https://jsonmock.hackerrank.com/api/asteroids/search
```

The API supports pagination using `page` and supports filtering by `discovery_date`.

Implement:

```python
def asteroidMonitor(year, pha):
```

Parameters:

- `year`: discovery year.
- `pha`: either `"Y"` or `"N"`, indicating whether the asteroid is potentially hazardous.

Return a list of asteroid `designation` values where:

- `discovery_date` matches the requested year.
- `pha` matches the requested value.

Sort results by:

1. `period_yr` ascending.
2. `designation` ascending when `period_yr` is tied.

If `period_yr` is missing, empty, or null, treat it as `0`.

## Edge Cases Detected

- API response can contain multiple pages.
- `data` can be empty.
- `period_yr` can be missing.
- `period_yr` can be `None`.
- `period_yr` can be an empty string.
- Multiple asteroids can have the same `period_yr` and must then be sorted by `designation`.
- The function must return an empty list when no asteroids match.
- The function should return only the list and should not print anything.

## Source Code
See `solution.py`.
