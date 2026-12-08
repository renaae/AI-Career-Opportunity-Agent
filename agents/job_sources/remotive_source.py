"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Remotive Job Source
Version: 1.2

Purpose:
Provide a modular interface for secure
Remotive job discovery.
"""

from agents.job_discovery import JobDiscoveryAgent


class RemotiveSource:

    SOURCE_NAME = "Remotive"

    def __init__(self):

        self.agent = JobDiscoveryAgent()

    def fetch_jobs(self):

        return self.agent.fetch_jobs()

    def discover_jobs(self):

        return self.agent.discover_jobs()

    def get_source_name(self):

        return self.SOURCE_NAME


if __name__ == "__main__":

    source = RemotiveSource()

    print("=" * 60)
    print("REMOTIVE JOB SOURCE")
    print("=" * 60)

    try:

        jobs = source.discover_jobs()

        print("Source:", source.get_source_name())
        print("Matching opportunities:", len(jobs))

        for job in jobs:

            print("-" * 50)
            print("Title:", job["job_title"])
            print("Company:", job["company"])
            print("Location:", job["location"])
            print("Salary:",
                  job["salary_raw"] or "Not disclosed")
            print("Application:", job["application_url"])

    except RuntimeError as error:

        print("Remotive source error:", error)
        raise SystemExit(1)
