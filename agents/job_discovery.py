
"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Job Discovery Agent
Version: 1.1

Security Remediation:
Bandit B310 / CWE-22
HTTPS enforcement and approved endpoint validation.
"""

import json
import re
import http.client

from urllib.parse import urlsplit

from agents.config import TARGET_JOB_TITLES


class JobDiscoveryAgent:

    APPROVED_HOST = "remotive.com"
    APPROVED_PATH = "/api/remote-jobs"

    def __init__(self):

        self.api_url = (
            "https://remotive.com/api/remote-jobs"
        )

        self.target_titles = TARGET_JOB_TITLES

    # ======================================
    # SECURITY VALIDATION
    # ======================================

    def validate_api_url(self, url):

        parsed = urlsplit(url)

        if (
            parsed.scheme != "https"
            or parsed.netloc != self.APPROVED_HOST
            or parsed.path != self.APPROVED_PATH
            or parsed.query
            or parsed.fragment
        ):
            raise ValueError(
                "Unauthorized job discovery API URL."
            )

        return parsed

    # ======================================
    # RETRIEVE JOB OPPORTUNITIES
    # ======================================

    def fetch_jobs(self):

        connection = None

        try:

            parsed = self.validate_api_url(
                self.api_url
            )

            connection = http.client.HTTPSConnection(
                self.APPROVED_HOST,
                timeout=30
            )

            connection.request(
                "GET",
                parsed.path,
                headers={
                    "User-Agent":
                        "AI-Career-Opportunity-Agent/1.1",
                    "Accept": "application/json"
                }
            )

            response = connection.getresponse()

            # Redirects and unsuccessful responses
            # are rejected rather than followed.

            if response.status != 200:

                raise ValueError(
                    f"Unexpected HTTP status: "
                    f"{response.status}"
                )

            # Limit response size to 20 MiB.

            max_size = 20 * 1024 * 1024

            raw_data = response.read(max_size + 1)

            if len(raw_data) > max_size:

                raise ValueError(
                    "API response exceeds size limit."
                )

            data = json.loads(raw_data)

            if not isinstance(data, dict):

                raise ValueError(
                    "Invalid API response format."
                )

            jobs = data.get("jobs", [])

            if not isinstance(jobs, list):

                raise ValueError(
                    "Invalid job response."
                )

            return jobs

        except (
            OSError,
            ValueError,
            http.client.HTTPException
        ) as error:

            raise RuntimeError(
                f"Job discovery request failed: {error}"
            ) from error

        finally:

            if connection is not None:

                connection.close()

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

            if (
                target_title
                and f" {target_title} "
                in f" {normalized} "
            ):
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
