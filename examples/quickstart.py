"""LinkedIn Profile Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_linkedin_profile import LinkedinProfile

client = LinkedinProfile()  # reads SCRAPIER_API_KEY

profile = client.profile("https://www.linkedin.com/in/parrsam/")
print(profile["name"], profile["headline"])
for role in profile["experience"]:
    print(role)
