"""
AI Career Opportunity Agent
An Obtainable AI(TM) Product Initiative

Product Owner: Rena Cummings
Component: Automated Orchestrator Testing
Version: 1.0

Purpose:
Validate workflow coordination, opportunity
classification, error handling, and dry-run safety.
"""

import unittest
from unittest.mock import MagicMock
from uuid import UUID

from agents.orchestrator import (
    CareerOpportunityOrchestrator
)


class TestCareerOpportunityOrchestrator(unittest.TestCase):

    def setUp(self):
        self.orchestrator = CareerOpportunityOrchestrator()

        self.job = {
            "job_id": "TEST-001",
            "source": "synthetic_test",
            "title": "Senior AI Product Manager",
            "company": "Example AI Company",
            "annualized_min": 225000,
            "annualized_max": 275000,
            "currency": "USD",
            "compensation_type": "base_salary",
            "salary_verified": True,
            "remote_verified": True,
            "geographic_eligible": True,
            "job_url": "https://example.com/careers"
        }

        self.match_result = {
            "match_score": 96,
            "qualified": True
        }

        self.orchestrator.notification_agent = MagicMock()

        self.orchestrator.notification_agent.generate_new_job_alert.return_value = None

        self.orchestrator.notification_agent.generate_salary_alert.return_value = None

        self.orchestrator.notification_agent.generate_daily_summary.return_value = {}

    # TC-001: Initialization

    def test_initialization(self):
        self.assertEqual(
            self.orchestrator.version, "1.0"
        )
        self.assertEqual(
            self.orchestrator.workflow_history, []
        )

    # TC-002: Dry-run safety configuration

    def test_dry_run_enabled(self):
        self.assertTrue(
            self.orchestrator.application_agent.dry_run
        )

    # TC-003: High-priority opportunity

    def test_high_priority_opportunity(self):
        self.orchestrator.notification_agent.evaluate_opportunity.return_value = {
            "priority": "HIGH"
        }

        result = self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        self.assertEqual(
            result["workflow_status"],
            "QUALIFIED"
        )

        self.assertEqual(
            result["application_status"],
            "AWAITING_RESUME_AND_APPROVAL"
        )

    # TC-004: Medium-priority opportunity

    def test_medium_priority_opportunity(self):
        self.orchestrator.notification_agent.evaluate_opportunity.return_value = {
            "priority": "MEDIUM"
        }

        result = self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        self.assertEqual(
            result["workflow_status"],
            "REVIEW_REQUIRED"
        )

    # TC-005: Below-priority threshold

    def test_low_priority_opportunity(self):
        self.orchestrator.notification_agent.evaluate_opportunity.return_value = {
            "priority": "LOW"
        }

        result = self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        self.assertEqual(
            result["workflow_status"],
            "BELOW_PRIORITY_THRESHOLD"
        )

    # TC-006: Missing required job information

    def test_missing_job_information(self):
        for field in ("job_id", "source"):
            with self.subTest(field=field):
                invalid_job = self.job.copy()
                invalid_job.pop(field)

                result = self.orchestrator.process_opportunity(
                    invalid_job,
                    self.match_result
                )

                self.assertEqual(
                    result["workflow_status"],
                    "ERROR"
                )

                self.assertIn(
                    "ValueError",
                    result["errors"]
                )

    # TC-007: Batch processing

    def test_batch_processing(self):
        self.orchestrator.notification_agent.evaluate_opportunity.return_value = {
            "priority": "HIGH"
        }

        opportunities = [
            {
                "job": self.job,
                "match_result": self.match_result
            },
            {
                "job": {
                    **self.job,
                    "job_id": "TEST-002"
                },
                "match_result": self.match_result
            }
        ]

        results = self.orchestrator.process_job_batch(
            opportunities
        )

        self.assertEqual(len(results), 2)

        self.assertTrue(
            all(
                result["workflow_status"] == "QUALIFIED"
                for result in results
            )
        )

    # TC-008: Workflow history and traceability

    def test_workflow_history(self):
        self.orchestrator.notification_agent.evaluate_opportunity.return_value = {
            "priority": "HIGH"
        }

        result = self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        self.assertEqual(
            len(self.orchestrator.workflow_history),
            1
        )

        self.assertEqual(
            self.orchestrator.workflow_history[0],
            result
        )

        UUID(result["workflow_id"])

        self.assertTrue(result["timestamp"])

    # TC-009: Workflow summary

    def test_workflow_summary(self):
        summary = (
            self.orchestrator.generate_workflow_summary()
        )

        self.assertIsInstance(summary, dict)

        self.assertEqual(
            summary["execution_mode"],
            "SIMULATION"
        )

        self.assertEqual(
            summary["workflow_errors"],
            0
        )

    # TC-010: Human approval workflow routing

    def test_human_approval_required(self):
        self.orchestrator.notification_agent.evaluate_opportunity.return_value = {
            "priority": "HIGH"
        }

        self.orchestrator.application_agent = MagicMock()

        result = self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        self.assertEqual(
            result["application_status"],
            "AWAITING_RESUME_AND_APPROVAL"
        )

        self.orchestrator.application_agent.submit_application.assert_not_called()


if __name__ == "__main__":
    unittest.main()
