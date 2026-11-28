"""Official Python client for the Scrapier ``linkedin-profile`` endpoint.

Scrape a public LinkedIn profile: experience, education and activity.

Reads a public LinkedIn profile in one request -- the headline, the
about text, the full experience and education history, the languages,
awards, projects and publications, and the person's recent posts.

Everything the profile page shows a logged-out visitor, as one record.

::

    from scrapier_linkedin_profile import LinkedinProfile

    client = LinkedinProfile(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    profile = client.profile("https://www.linkedin.com/in/parrsam/")
    print(profile["name"], profile["headline"])
    for role in profile["experience"]:
        print(role)

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncLinkedinProfile` is the same surface, awaited.

One package per endpoint: this one wraps ``linkedin-profile`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncLinkedinProfile
from .client import LinkedinProfile
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "LinkedinProfile",
    "AsyncLinkedinProfile",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
]
