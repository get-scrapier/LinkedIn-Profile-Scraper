# Changelog

All notable changes to `scrapier-linkedin-profile` are recorded here.
This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `linkedin-profile` endpoint.

### Added

- `LinkedinProfile` and `AsyncLinkedinProfile`, with identical surfaces.
- `profile` and `profile_page`.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-linkedin-profile` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `url` for the wire's `urls`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **Field naming is mixed.** ``connections_count`` is snake_case while
``disambiguatingDescription`` and ``recentPosts`` are camelCase -- the
snake_case ones are the server's own additions and the camelCase ones
are LinkedIn's.

- **``connections`` and ``connections_count`` are different things**:
one is LinkedIn's display form (which caps at "500+") and the other a
number. For anyone well-connected the display form tells you nothing.

- **Only public profiles.** LinkedIn shows a logged-out visitor a
reduced page, so a profile that restricts public visibility returns thin
sections rather than failing -- an empty ``experience`` is a privacy
setting, not a scrape error.

- ``recentPosts`` is a preview. For a full walk of someone's posts use
``scrapier-linkedin-posts`` with their profile URL.

[0.1.0]: https://github.com/devscraper-007/scrapier-linkedin-profile/releases/tag/v0.1.0
