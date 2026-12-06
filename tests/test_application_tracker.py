"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Functional Testing
Version: 1.0
"""

import unittest
import tempfile

from pathlib import Path
from database.application_tracker import ApplicationTracker


class TestApplicationTracker(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.addCleanup(self.temp_dir.cleanup)

        self.tracker = ApplicationTracker(
            Path(self.temp_dir.name) / "test.db"
        )

        self.sample_job = {
            "company": "Example AI Corporation",
            "job_title": "Senior AI Product Manager",
            "job_url": "https://example.com/jobs/001",
            "location": "United States",
            "remote_status": "Remote",
            "salary_min": 225000,
            "salary_max": 275000,
            "currency": "USD",
            "match_score": 96
        }

    # TEST 01 - Database storage

    def test_add_job(self):

        job_id = self.tracker.add_job(
            self.sample_job
        )

        self.assertIsNotNone(job_id)

        jobs = self.tracker.get_jobs()

        self.assertEqual(len(jobs), 1)

    # TEST 02 - Duplicate prevention

    def test_duplicate_job(self):

        first_id = self.tracker.add_job(
            self.sample_job
        )

        second_id = self.tracker.add_job(
            self.sample_job
        )

        self.assertEqual(first_id, second_id)

        self.assertEqual(
            len(self.tracker.get_jobs()), 1
        )

    # TEST 03 - High-value salary

    def test_high_value_salary(self):

        self.tracker.add_job(self.sample_job)

        results = self.tracker.get_high_value_jobs(
            200000
        )

        self.assertEqual(len(results), 1)

    # TEST 04 - Salary below threshold

    def test_salary_below_threshold(self):

        job = self.sample_job.copy()

        job["salary_min"] = 150000
        job["salary_max"] = 180000

        self.tracker.add_job(job)

        results = self.tracker.get_high_value_jobs(
            200000
        )

        self.assertEqual(len(results), 0)

    # TEST 05 - Invalid salary range

    def test_invalid_salary(self):

        job = self.sample_job.copy()

        job["salary_min"] = 300000
        job["salary_max"] = 200000

        with self.assertRaises(ValueError):

            self.tracker.add_job(job)

    # TEST 06 - Remote status storage

    def test_remote_status(self):

        self.tracker.add_job(self.sample_job)

        jobs = self.tracker.get_jobs()

        self.assertEqual(
            jobs[0]["remote_status"],
            "Remote"
        )

    # TEST 07 - Candidate match threshold

    def test_candidate_match_threshold(self):

        job = self.sample_job.copy()

        job["match_score"] = 70

        self.tracker.add_job(job)

        results = self.tracker.get_high_value_jobs(
            200000,
            minimum_match_score=85
        )

        self.assertEqual(len(results), 0)

    # TEST 08 - Human approval required

    def test_unauthorized_submission(self):

        job_id = self.tracker.add_job(
            self.sample_job
        )

        self.tracker.update_status(
            job_id, "Qualified"
        )

        self.tracker.update_status(
            job_id, "Pending Approval"
        )

        with self.assertRaises(
            (ValueError, PermissionError)
        ):

            self.tracker.update_status(
                job_id,
                "Submitted",
                submission_confirmed=True
            )

    # TEST 09 - Approved application

    def test_approved_application(self):

        job_id = self.tracker.add_job(
            self.sample_job
        )

        self.tracker.update_status(
            job_id, "Qualified"
        )

        self.tracker.update_status(
            job_id, "Pending Approval"
        )

        self.tracker.approve_application(job_id)

        self.tracker.update_status(
            job_id,
            "Submitted",
            submission_confirmed=True
        )

        jobs = self.tracker.get_jobs()

        self.assertEqual(
            jobs[0]["application_status"],
            "Submitted"
        )

    # TEST 10 - Submission confirmation

    def test_submission_confirmation(self):

        job_id = self.tracker.add_job(
            self.sample_job
        )

        self.tracker.update_status(
            job_id, "Qualified"
        )

        self.tracker.update_status(
            job_id, "Pending Approval"
        )

        self.tracker.approve_application(job_id)

        with self.assertRaises(ValueError):

            self.tracker.update_status(
                job_id,
                "Submitted"
            )

    # TEST 11 - Audit trail

    def test_audit_history(self):

        job_id = self.tracker.add_job(
            self.sample_job
        )

        history = self.tracker.get_audit_history(
            job_id
        )

        self.assertEqual(len(history), 1)

        self.assertEqual(
            history[0]["action"],
            "JOB_DISCOVERED"
        )

    # TEST 12 - Application summary

    def test_application_summary(self):

        self.tracker.add_job(self.sample_job)

        summary = self.tracker.get_summary()

        self.assertEqual(
            summary["total_opportunities"], 1
        )

        self.assertEqual(
            summary["total_submitted"], 0
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)
