[![LinkedIn Profile Scraper API by Scrapier](assets/banner.svg)](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=linkedin-profile-scraper)

# LinkedIn Profile Scraper for Python

Scrape a public LinkedIn profile to JSON: headline, experience, education and activity. Built on the [Scrapier API](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=linkedin-profile-scraper):
one HTTPS request, no headless browser to run, no parser to maintain.

[![tests](https://github.com/get-scrapier/LinkedIn-Profile-Scraper/actions/workflows/test.yml/badge.svg)](https://github.com/get-scrapier/LinkedIn-Profile-Scraper/actions/workflows/test.yml)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)](pyproject.toml)
[![Get a free API key](https://img.shields.io/badge/Get_a_free_API_key-F4511E)](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=linkedin-profile-scraper)

[Quickstart](#quickstart) · [Fields](#what-it-does) · [CLI](#command-line) · [FAQ](#faq)

## Quickstart

1. Get an API key from the [Scrapier dashboard](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=linkedin-profile-scraper). No credit card needed to start.
2. Install:

   ```bash
   pip install git+https://github.com/get-scrapier/LinkedIn-Profile-Scraper
   ```

3. Run:

```python
from scrapier_linkedin_profile import LinkedinProfile

client = LinkedinProfile(api_key="sk_live_...")   # or set SCRAPIER_API_KEY

profile = client.profile("https://www.linkedin.com/in/parrsam/")
print(profile["name"], profile["headline"])
for role in profile["experience"]:
    print(role)
```

The same code is in [`examples/quickstart.py`](examples/quickstart.py).

## Use cases

- **Lead enrichment**
- **Recruiting research**
- **CRM data refresh**
- **Market mapping**

## What it does

Reads a public LinkedIn profile in one request -- the headline, the
about text, the full experience and education history, the languages,
awards, projects and publications, and the person's recent posts.

Everything the profile page shows a logged-out visitor, as one record.

Wraps the Scrapier `linkedin-profile` endpoint.

## Calling it

```python
record = client.profile(url)   # a plain dict
page = client.profile_page(url)
page.item           # the same record
page.data           # the whole envelope
```

One request, one record. An input the API has no record for comes back
as an empty dict rather than raising.

## Fields you actually get back

Observed on live responses, not copied from a schema.

| Field | Notes |
|---|---|
| `name`, `headline`, `location` | who they are |
| `about` | the about section |
| `experience` | the roles, in order |
| `education` | the schools |
| `connections`, `connections_count`, `followers` | the audience |
| `languages`, `awards`, `projects`, `publications` | the sections most profiles leave empty |
| `articles`, `recentPosts`, `activity` | what they have published and done lately |
| `memberOf` | the groups and organisations listed |
| `image` | the avatar |
| `disambiguatingDescription` | LinkedIn's own one-line summary of the person |
| `input_url` | echoes your input |

## Quirks worth knowing

**Field naming is mixed.** ``connections_count`` is snake_case while
``disambiguatingDescription`` and ``recentPosts`` are camelCase -- the
snake_case ones are the server's own additions and the camelCase ones
are LinkedIn's.

**``connections`` and ``connections_count`` are different things**: one
is LinkedIn's display form (which caps at "500+") and the other a
number. For anyone well-connected the display form tells you nothing.

**Only public profiles.** LinkedIn shows a logged-out visitor a reduced
page, so a profile that restricts public visibility returns thin
sections rather than failing -- an empty ``experience`` is a privacy
setting, not a scrape error.

``recentPosts`` is a preview. For a full walk of someone's posts use
``scrapier-linkedin-posts`` with their profile URL.

## Async

`AsyncLinkedinProfile` exposes every method `LinkedinProfile` does, with
identical arguments.

```python
import asyncio
from scrapier_linkedin_profile import AsyncLinkedinProfile

async def main():
    async with AsyncLinkedinProfile() as client:
        rows = await client.profile(url)

asyncio.run(main())
```

## Bulk jobs

For hundreds of inputs, submit one background job instead of paging:

```python
job = client.bulk([...], max_items=1000)   # up to 10,000 per input
print(job.job_id, job.status)

rows = job.wait(timeout=1800, poll_interval=5)
```

Reattach from another process with `client.job(job_id)`, then read
`job.data`.

Submits are deduplicated server-side on the request parameters, so an
identical submit returns the job the first one created — including when
that job **failed**. Vary a parameter to force a fresh attempt.

## Errors

Everything derives from `ScrapierError`, so one `except` can catch the
lot while you still get to be specific when it matters.

```python
from scrapier_linkedin_profile import InsufficientCreditsError, RateLimitError, ScrapierError

try:
    rows = client.profile(url)
except InsufficientCreditsError as exc:
    print(f"out of credits: {exc.balance} left, {exc.required} needed")
except RateLimitError as exc:
    print(f"slow down for {exc.retry_after}s")
except ScrapierError as exc:
    print(f"something else: {exc}")
```

| Exception | When |
|---|---|
| `ConfigurationError` | no API key, or a reserved parameter was passed |
| `TransportError` | the request never got a response |
| `BadRequestError` | 400 — bad input |
| `AuthenticationError` | 401 — bad or missing key |
| `InsufficientCreditsError` | 402 with a balance — carries `.balance` and `.required` |
| `NotFoundError` | 404 |
| `RateLimitError` | 429 — carries `.retry_after` |
| `ScrapeTimeoutError` | 504 — the scrape itself ran out of time |
| `ServiceUnavailableError` | 503 |
| `ServerError` | 5xx |
| `JobFailedError` | a bulk job finished in `failed` — carries `.errors` |
| `APIError` | the base for anything with a status code |

429, 503, 5xx and transport failures are retried automatically with
jittered backoff that honours `Retry-After`. 400, 401, 404 and a 402
about your balance are not — retrying those only wastes time.

## Command line

```bash
export SCRAPIER_API_KEY=sk_live_...

scrapier-linkedin-profile <url>
```

JSON on stdout and nothing else, so it pipes. Global flags (`--api-key`,
`--base-url`, `--timeout`, `--jsonl`, `--indent`) work anywhere on the
line. Exit codes: `0` success, `2` usage or configuration, `3` API
error.

## Client reference

```python
LinkedinProfile(
    api_key=None,        # falls back to $SCRAPIER_API_KEY
    base_url=None,       # falls back to $SCRAPIER_BASE_URL, then the default
    timeout=120.0,
    max_retries=3,       # for 429/503/5xx and transport failures
    http_client=None,    # bring your own httpx.Client
)
```

The key is sent in the `X-API-Key` header only — never in a URL or a
request body, so it will not end up in a proxy log.

Every call also accepts `method="GET"` if you would rather the
parameters went in the query string, `use_proxy=True` to route the
scrape through Scrapier's proxy pool, and `raw_data=True` to get the
upstream payloads instead of parsed rows.

Python 3.9+. The only dependency is `httpx`. Ships `py.typed`.

## FAQ

### Is this LinkedIn Profile Scraper free?
The client code is MIT-licensed. It needs a Scrapier API key, and requests are
billed in credits; failed requests are not billed. See
[pricing](https://scrapier.io/pricing?utm_source=github&utm_medium=referral&utm_content=linkedin-profile-scraper). You can start without a credit card.

### Do I need proxies or a headless browser?
No. The scrape runs on Scrapier's servers and returns JSON.

### How do I scrape in bulk?
Use [bulk jobs](#bulk-jobs): submit many inputs as one background job, then `job.wait()`.

### Can an AI agent use this?
Yes. See [`AGENTS.md`](AGENTS.md), or connect the
[Scrapier MCP server](https://docs.scrapier.io/ai/mcp/?utm_source=github&utm_medium=referral&utm_content=linkedin-profile-scraper).

## More from Scrapier

180+ endpoints across 35+ platforms: [browse them all](https://github.com/get-scrapier).

## Support

[Open an issue](https://github.com/get-scrapier/LinkedIn-Profile-Scraper/issues) or read the [docs](https://docs.scrapier.io/?utm_source=github&utm_medium=referral&utm_content=linkedin-profile-scraper).

## License

MIT. See [LICENSE](LICENSE).
