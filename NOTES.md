# NOTES
- Broke 1: `min_years` took the LAST number, so "0-2 yrs" -> 2 and "1-3 years" -> 3; freshers were dropped. Now takes the lowest number.
- Broke 2: `normalize_city` looked up aliases case-sensitively ("Bangalore" missed). Now lowercases for lookup and collapses spaces.
- Broke 3: `dedupe` compared raw strings, so "DATA ANALYST"/"pune" duplicates survived. Key is now lowercased company+title+normalised city; URL is ignored so utm params can't cause dupes.
- Added `search()` (city, role_contains, fresher_only=True), newest first, plus FastAPI `GET /jobs?city=&q=` in app.py. Search also dedupes and normalises, so raw or cleaned input both work.
- Added tests/test_search.py (8 tests); original tests untouched. 12/12 pass.
- Threw away: stripping utm params from output URLs (didn't want to change data the spec didn't mention).
- Also added a static frontend (index.html + feed.js) that reuses the same rules in JS; same counts as the Python . Filters sync to the URL  and there is a Clear button; checked in headless Chromium at 360px.
- Not done: <deployment status: fill in honestly>. Ties on posted_on keep file order; no pagination; bad dates aren't validated.
