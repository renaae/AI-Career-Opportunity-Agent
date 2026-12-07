
"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Live API Validation
Version: 1.0
"""

import os
import time
import unittest

from urllib.parse import urlparse
from unittest.mock import patch
from agents.job_discovery import JobDiscoveryAgent


@unittest.skipUnless(
    os.getenv("RUN_LIVE_API_TESTS") == "1",
    "Live API testing must be explicitly enabled."
)
class TestLiveJobDiscovery(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.agent = JobDiscoveryAgent()

        start = time.perf_counter()

        cls.raw_jobs = cls.agent.fetch_jobs()

        cls.response_time = (
            time.perf_counter() - start
        )

        with patch.object(
            cls.agent,
            "fetch_jobs",
            return_value=cls.raw_jobs
        ):
            cls.matched_jobs = (
                cls.agent.discover_jobs()
            )

        print("\nLIVE API VALIDATION")
        print("Total jobs:", len(cls.raw_jobs))
        print("Matched jobs:", len(cls.matched_jobs))
        print(
            "Response time:",
            round(cls.response_time, 3),
            "seconds"
        )

    def test_live_api_connection(self):

        self.assertIsInstance(
            self.raw_jobs, list
        )

    def test_live_job_availability(self):

        self.assertGreater(
            len(self.raw_jobs), 0
        )

    def test_api_response_time(self):

        self.assertLessEqual(
            self.response_time, 60
        )

    def test_job_title_matching(self):

        for job in self.matched_jobs:

            self.assertTrue(
                self.agent.match_job_title(
                    job["job_title"]
                )
            )

    def test_remote_job_classification(self):

        for job in self.matched_jobs:

            self.assertEqual(
                job["work_arrangement"],
                "remote"
            )

    def test_duplicate_prevention(self):

        keys = [
            job["job_id"]
            or job["application_url"]
            for job in self.matched_jobs
        ]

        self.assertEqual(
            len(keys), len(set(keys))
        )

    def test_application_urls(self):

        for job in self.matched_jobs:

            parsed = urlparse(
                job["application_url"]
            )

            self.assertEqual(
                parsed.scheme, "https"
            )

            self.assertTrue(parsed.hostname)

            self.assertIsNone(parsed.username)
            self.assertIsNone(parsed.password)

    def test_salary_information(self):

        for job in self.matched_jobs:

            self.assertIn(
                "salary_raw", job
            )

            print(
                job["job_title"],
                "|",
                job["company"],
                "|",
                job["salary_raw"]
                or "Salary not disclosed"
            )

    def test_discovery_summary(self):

        print("\nJOB DISCOVERY SUMMARY")

        for job in self.matched_jobs[:10]:

            print("-" * 50)
            print("Title:", job["job_title"])
            print("Company:", job["company"])
            print("Location:", job["location"])
            print(
                "Salary:",
                job["salary_raw"]
                or "Not disclosed"
            )
            print(
                "Application:",
                job["application_url"]
            )


if __name__ == "__main__":

    unittest.main(verbosity=2)
