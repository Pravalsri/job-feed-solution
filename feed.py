"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}


def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)


def normalize_city(city):
    # Aliases are matched case-insensitively ("bangalore", "Bangalore", " BANGALORE ").
    c = " ".join((city or "").split())
    return CITY_ALIASES.get(c.lower(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    # "0-2 yrs" accepts 0 years, "1-3 years" accepts 1: the LOWEST number counts.
    return min(int(n) for n in nums) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1


def _key_part(text):
    return " ".join((text or "").split()).lower()


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city).

    Case, extra spaces and city aliases are ignored. The URL is not part of the
    key, so tracking params like ?utm_source=feed cannot create duplicates.
    The first listing is kept.
    """
    seen, out = set(), []
    for j in jobs:
        k = (_key_part(j.get("company")), _key_part(j.get("title")), _key_part(normalize_city(j.get("city"))))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and/or a title keyword. Newest first.

    - city: matched after normalisation, so "bangalore" finds "Bengaluru".
    - role_contains: case-insensitive substring of the title.
    - fresher_only: keep only posts that accept 0-1 years (default True).
    Duplicates are removed and cities normalised, so raw or cleaned input both work.
    """
    city_q = normalize_city(city) if city and city.strip() else None
    role_q = _key_part(role_contains) if role_contains else None

    out = []
    for j in dedupe(jobs):
        if fresher_only and not is_fresher(j):
            continue
        j = dict(j, city=normalize_city(j.get("city")))
        if city_q and j["city"] != city_q:
            continue
        if role_q and role_q not in _key_part(j.get("title")):
            continue
        out.append(j)
    # ISO dates sort correctly as strings; reverse=True keeps ties in original order.
    out.sort(key=lambda j: j.get("posted_on") or "", reverse=True)
    return out
