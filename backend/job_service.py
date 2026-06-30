import os
import httpx

from dotenv import load_dotenv
from pathlib import Path
from datetime import datetime

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / ".env")

API_KEY = os.getenv("JSEARCH_API_KEY")
HOST = os.getenv("JSEARCH_HOST")

print("API_KEY =", API_KEY)
print("HOST =", HOST)


BASE_URL = f"https://{HOST}/search-v2"


async def fetch_jobs(query="Software Engineer", page=1):
    headers = {
        "X-RapidAPI-Key": API_KEY,
        "X-RapidAPI-Host": HOST,
    }

    params = {
        "query": query,
        "page": 1,
        "num_pages": 1,
        "country": "in",
        "date_posted": "all",
    }

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.get(
            BASE_URL,
            headers=headers,
            params=params,
        )

    response.raise_for_status()

    data = response.json()

    print("========== JSEARCH RESPONSE ==========")
    print(data)
    print("======================================")

    return data.get("data", {}).get("jobs", [])

    


def normalize_job(job):
    return {
        "title": job.get("job_title"),
        "company": job.get("employer_name"),
        "location": job.get("job_city") or job.get("job_country"),
        "type": "internship"
        if "intern" in (job.get("job_title", "").lower())
        else "full_time",
        "description": job.get("job_description"),
        "apply_url": job.get("job_apply_link"),
        "posted_at": job.get("job_posted_at_datetime_utc"),
        "skills_required": [],
        "skills_preferred": [],
        "graduation_years": [],
        "min_cgpa": None,
        "source": "JSearch",
        "created_at": datetime.utcnow().isoformat(),
    }
def is_relevant(job):
    location = (job.get("location") or "").lower()

    allowed_locations = [
        "delhi",
        "new delhi",
        "gurgaon",
        "gurugram",
        "noida",
    ]

    if not any(city in location for city in allowed_locations):
        return False

    return True


async def get_latest_jobs():

    search_queries = [
        "Software Engineer Intern",
        "Data Science Intern",
        "Machine Learning Intern",
        "Python Developer",
        "AI Engineer",
        "Backend Developer",
        "Software Engineer Fresher",
    ]

    all_jobs = []

    seen = set()

    for query in search_queries:

        try:

            jobs = await fetch_jobs(query)

            for job in jobs:

                formatted = normalize_job(job)

                if not is_relevant(formatted):
                    continue

                key = (
                    formatted["title"],
                    formatted["company"],
                    formatted["location"],
                )

                if key in seen:
                    continue

                seen.add(key)

                all_jobs.append(formatted)

        except Exception as e:

            print("Job API Error:", e)

    return all_jobs


async def get_matching_jobs(profile):

    jobs = await get_latest_jobs()

    skills = {
        s.lower()
        for s in profile.get("skills", [])
    }

    ranked = []

    for job in jobs:

        score = 0

        title = (job.get("title") or "").lower()

        description = (job.get("description") or "").lower()

        for skill in skills:

            if skill in title:
                score += 15

            if skill in description:
                score += 8

        if "intern" in title:
            score += 10

        ranked.append(
            {
                **job,
                "match_score": score,
            }
        )

    ranked.sort(
        key=lambda x: x["match_score"],
        reverse=True,
    )

    return ranked