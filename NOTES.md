# NOTES

Track: frontend was my main focus. I also fixed the Python module and added a search function.

What broke
1. min_years read the last number in the experience text, so "0-2 yrs" counted as 2 and fresher jobs were dropped. It now uses the smallest number.
2. normalize_city only matched "bangalore" in lowercase, so "Bangalore" kept the wrong name. It now lowercases the text before the lookup.
3. dedupe compared company, title and city exactly as typed, so "DATA ANALYST" / "pune" counted as a different job. It now ignores case, extra spaces and the URL.

What I added: search() in jobfeed/feed.py, and a mobile-first page (index.html + feed.js) with keyword and city filters. Filters are saved in the URL, and there is a Clear filters button. Live on GitHub Pages.

How I worked: I used Claude to help find the bugs and write the search function and the page. I ran the tests myself (12 passed), ran the page locally, and deployed it to GitHub Pages. I uploaded the repo myself.

What I did not do: No pagination. I tested on my device , not on Safari.

Prompts that Iused 
1-define the task , guide me to create it , let me know about this company and all things
2- I had read the whole code i a giving you my dear claude and I am also adding what are the possible bugs accoding to me let me know they are right or wrong and in case they are wrong let me know correct one 
3-Guide me with regard of deloyment and other best thing that i should edt here so that we can solve this make it far better than other 
