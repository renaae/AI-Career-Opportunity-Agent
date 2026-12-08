

"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Live API Validation
Version: 1.1

Enhancement:
Job Discovery Diagnostics and Rejection Reporting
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

        print(
            "Configured job titles:",
            len(cls.agent.target_titles)
        )

        print("Total jobs:", len(cls.raw_jobs))
        print("Matched jobs:", len(cls.matched_jobs))

        print(
            "Response time:",
            round(cls.response_time, 3),
            "seconds"
        )

    # ======================================
    # API CONNECTION TESTS
    # ======================================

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

    # ======================================
    # JOB MATCHING TESTS
    # ======================================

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

    # ======================================
    # JOB DISCOVERY DIAGNOSTICS
    # ======================================

    def test_job_discovery_diagnostics(self):

        print("\n" + "=" * 60)
        print("JOB DISCOVERY DIAGNOSTICS")
        print("=" * 60)

        accepted = 0
        rejected = 0
        seen_jobs = set()

        for number, raw_job in enumerate(
            self.raw_jobs, start=1
        ):

            print("\n" + "-" * 60)
            print("Job Number:", number)

            if not isinstance(raw_job, dict):

                rejected += 1

                print("Result: REJECTED")
                print("Reason: Invalid job record")

                continue

            job = self.agent.normalize_job(raw_job)

            title_match = self.agent.match_job_title(
                job["job_title"]
            )

            unique_key = (
                job["job_id"]
                or job["application_url"]
            )

            print("Job Title:", repr(job["job_title"]))
            print("Company:", repr(job["company"]))
            print("Location:", repr(job["location"]))
            print("Category:", repr(job["category"]))

            print(
                "Employment Type:",
                repr(job["employment_type"])
            )

            print(
                "Published Salary:",
                repr(
                    job["salary_raw"]
                    or "Not disclosed"
                )
            )

            print(
                "Title Match:",
                title_match
            )

            if not title_match:

                rejected += 1

                print("Result: REJECTED")
                print("Reason: Job title not matched")

            elif not unique_key:

                rejected += 1

                print("Result: REJECTED")
                print("Reason: Missing job identifier")

            elif unique_key in seen_jobs:

                rejected += 1

                print("Result: REJECTED")
                print("Reason: Duplicate opportunity")

            else:

                seen_jobs.add(unique_key)
                accepted += 1

                print("Result: DISCOVERY MATCH")

        print("\n" + "=" * 60)
        print("DIAGNOSTIC SUMMARY")
        print("=" * 60)

        print("Total Retrieved:", len(self.raw_jobs))
        print("Discovery Matches:", accepted)
        print("Rejected Jobs:", rejected)

        self.assertEqual(
            accepted + rejected,
            len(self.raw_jobs)
        )

        self.assertEqual(
            accepted,
            len(self.matched_jobs)
        )

    # ======================================
    # MATCHED JOB SUMMARY
    # ======================================

    def test_discovery_summary(self):

        print("\nJOB DISCOVERY SUMMARY")

        if not self.matched_jobs:

            print("No matching opportunities found.")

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
