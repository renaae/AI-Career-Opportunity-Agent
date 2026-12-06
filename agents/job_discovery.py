"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Job Discovery Agent
Version: 1.0
"""

import json
import re

from urllib.request import Request, urlopen
from urllib.error import URLError

from agents.config import TARGET_JOB_TITLES


class JobDiscoveryAgent:

    def __init__(self):

        self.api_url = (
            "https://remotive.com/api/remote-jobs"
        )

        self.target_titles = TARGET_JOB_TITLES

    # ======================================
    # RETRIEVE JOB OPPORTUNITIES
    # ======================================

    def fetch_jobs(self):

        request = Request(
            self.api_url,
            headers={
                "User-Agent": "AI-Career-Opportunity-Agent/1.0",
                "Accept": "application/json"
            }
        )

        try:

            with urlopen(request, timeout=30) as response:

                data = json.load(response)

            jobs = data.get("jobs", [])

            if not isinstance(jobs, list):
                raise ValueError("Invalid job response.")

            return jobs

        except (URLError, ValueError, TimeoutError) as error:

            raise RuntimeError(
                f"Job discovery request failed: {error}"
            ) from error

    # ======================================
    # JOB TITLE MATCHING
    # ======================================

    def normalize_title(self, title):

        return re.sub(
            r"[^a-z0-9]+",
            " ",
            str(title or "").lower()
        ).strip()

    def match_job_title(self, title):

        normalized = self.normalize_title(title)

        for target in self.target_titles:

            target_title = self.normalize_title(target)

            if f" {target_title} " in f" {normalized} ":
                return True

        return False

    # ======================================
    # STANDARDIZE JOB INFORMATION
    # ======================================

    def normalize_job(self, job):

        return {
            "job_id": str(job.get("id") or ""),
            "job_title": job.get("title", ""),
            "company": job.get("company_name", ""),
            "category": job.get("category", ""),
            "employment_type": job.get("job_type", ""),
            "location": job.get(
                "candidate_required_location", ""
            ),
            "work_arrangement": "remote",
            "geographic_scope_verified": False,
            "salary_raw": job.get("salary", ""),
            "salary_min": None,
            "salary_max": None,
            "currency": None,
            "compensation_type": None,
            "pay_period": None,
            "publication_date": job.get(
                "publication_date", ""
            ),
            "description": job.get("description", ""),
            "application_url": job.get("url", ""),
            "source": "Remotive"
        }

    # ======================================
    # DISCOVER RELEVANT JOBS
    # ======================================

    def discover_jobs(self):

        raw_jobs = self.fetch_jobs()

        matched_jobs = []
        seen_jobs = set()

        for raw_job in raw_jobs:

            if not isinstance(raw_job, dict):
                continue

            job = self.normalize_job(raw_job)

            if not self.match_job_title(
                job["job_title"]
            ):
                continue

            unique_key = (
                job["job_id"]
                or job["application_url"]
            )

            if not unique_key:
                continue

            if unique_key in seen_jobs:
                continue

            seen_jobs.add(unique_key)

            matched_jobs.append(job)

        return matched_jobs


# ==========================================
# LIVE JOB DISCOVERY DEMONSTRATION
# ==========================================

if __name__ == "__main__":

    agent = JobDiscoveryAgent()

    print("=" * 60)
    print("AI CAREER OPPORTUNITY AGENT")
    print("Job Discovery Agent")
    print("=" * 60)

    try:

        jobs = agent.discover_jobs()

        print("Matching opportunities:", len(jobs))

        for job in jobs:

            print("\n" + "-" * 60)

            print("Job Title:", job["job_title"])
            print("Company:", job["company"])
            print("Location:", job["location"])
            print("Employment:", job["employment_type"])
            print(
                "Published Salary:",
                job["salary_raw"] or "Not disclosed"
            )
            print(
                "Publication Date:",
                job["publication_date"]
            )
            print("Source:", job["source"])
            print(
                "Application URL:",
                job["application_url"]
            )

    except RuntimeError as error:

        print(error)
        raise SystemExit(1)
