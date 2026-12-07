
"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Performance and Scalability Testing
Version: 1.0
"""

import time
import unittest

from unittest.mock import patch
from agents.job_discovery import JobDiscoveryAgent


class TestJobDiscoveryPerformance(unittest.TestCase):

    def setUp(self):

        self.agent = JobDiscoveryAgent()

        self.agent.target_titles = [
            "AI Product Manager",
            "Security Project Manager"
        ]

    # ======================================
    # GENERATE SYNTHETIC JOB DATA
    # ======================================

    def generate_jobs(self, count):

        return [
            {
                "id": index + 1,
                "title": "AI Product Manager",
                "company_name": f"Company {index}",
                "category": "Product",
                "job_type": "full_time",
                "candidate_required_location": "USA",
                "salary": "$200,000 - $250,000",
                "description": "AI and ML product management",
                "url": f"https://example.com/jobs/{index}"
            }
            for index in range(count)
        ]

    # ======================================
    # PERFORMANCE MEASUREMENT
    # ======================================

    def measure_performance(self, count, maximum_seconds):

        jobs = self.generate_jobs(count)

        with patch.object(
            self.agent,
            "fetch_jobs",
            return_value=jobs
        ):

            start_time = time.perf_counter()

            results = self.agent.discover_jobs()

            elapsed_time = time.perf_counter() - start_time

        self.assertEqual(len(results), count)

        self.assertLessEqual(
            elapsed_time,
            maximum_seconds
        )

        print(
            f"\nProcessed {count:,} jobs "
            f"in {elapsed_time:.4f} seconds."
        )

    # ======================================
    # SMALL WORKLOAD
    # ======================================

    def test_process_100_jobs(self):

        self.measure_performance(100, 1)

    # ======================================
    # MEDIUM WORKLOAD
    # ======================================

    def test_process_1000_jobs(self):

        self.measure_performance(1000, 3)

    # ======================================
    # LARGE WORKLOAD
    # ======================================

    def test_process_10000_jobs(self):

        self.measure_performance(10000, 10)

    # ======================================
    # DUPLICATE DETECTION
    # ======================================

    def test_large_duplicate_dataset(self):

        jobs = self.generate_jobs(1000)

        duplicate_jobs = jobs + jobs

        with patch.object(
            self.agent,
            "fetch_jobs",
            return_value=duplicate_jobs
        ):

            results = self.agent.discover_jobs()

        self.assertEqual(len(results), 1000)

    # ======================================
    # EMPTY DATASET
    # ======================================

    def test_empty_dataset(self):

        with patch.object(
            self.agent,
            "fetch_jobs",
            return_value=[]
        ):

            results = self.agent.discover_jobs()

        self.assertEqual(results, [])

    # ======================================
    # INVALID RECORD HANDLING
    # ======================================

    def test_invalid_job_records(self):

        jobs = self.generate_jobs(100)

        jobs.extend([
            None,
            "Invalid job",
            123,
            [],
            {}
        ])

        with patch.object(
            self.agent,
            "fetch_jobs",
            return_value=jobs
        ):

            results = self.agent.discover_jobs()

        self.assertEqual(len(results), 100)

    # ======================================
    # MIXED JOB TITLE FILTERING
    # ======================================

    def test_large_mixed_job_dataset(self):

        jobs = self.generate_jobs(1000)

        for index in range(500):

            jobs[index]["title"] = "Sales Associate"

        with patch.object(
            self.agent,
            "fetch_jobs",
            return_value=jobs
        ):

            results = self.agent.discover_jobs()

        self.assertEqual(len(results), 500)


if __name__ == "__main__":

    unittest.main(verbosity=2)
