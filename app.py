"""GET /jobs?city=Pune&q=analyst  ->  JSON list of fresher jobs, newest first."""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from jobfeed.feed import load, search

DATA = Path(__file__).parent / "data" / "jobs.json"
JOBS = load(str(DATA))

app = FastAPI(title="Job feed")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET"])


@app.get("/")
def root():
    return {"endpoints": ["/jobs?city=Pune&q=analyst&fresher_only=true"]}


@app.get("/jobs")
def jobs(city: Optional[str] = None, q: Optional[str] = None, fresher_only: bool = True):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
