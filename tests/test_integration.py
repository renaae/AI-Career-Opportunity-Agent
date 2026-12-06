
"""
AI Career Opportunity Agent
An Obtainable AI(TM) Product Initiative

Product Owner: Rena Cummings
Component: Automated Multi-Agent Integration Testing
Version: 1.0

Purpose:
Validate real agent coordination, opportunity evaluation,
notification generation, human authorization,
duplicate prevention, auditability, and simulation safety.
"""

import unittest
from copy import deepcopy

from agents.orchestrator import (
    CareerOpportunityOrchestrator
)

from agents.notification_agent import NotificationAgent

from agents.application_submission import (
    ApplicationSubmissionAgent
)

from agents.config import (
    MIN_ANNUAL_SALARY,
    ENABLE_SALARY_ALERTS
)


class TestAgentIntegration(unittest.TestCase):

    def setUp(self):

        self.orchestrator = CareerOpportunityOrchestrator()

        self.job = {
            "job_id": "INT-JOB-001",
            "source": "synthetic_integration",
            "title": "Senior AI Product Manager",
            "company": "Example AI Company",
            "annualized_min": MIN_ANNUAL_SALARY + 25000,
            "annualized_max": MIN_ANNUAL_SALARY + 75000,
            "currency": "USD",
            "compensation_type": "base_salary",
            "salary_verified": True,
            "remote_verified": True,
            "geographic_eligible": True,
            "job_url": "https://example.com/careers"
        }

        self.match_result = {
            "match_score": 100,
            "qualified": True
        }

        self.resume = {
            "target_position": self.job["title"],
            "target_company": self.job["company"],
            "professional_summary": (
                "Synthetic AI product management candidate."
            ),
            "resume_status": "APPROVED",
            "approved_for_submission": True
        }

        self.authorization = {
            "approved": True,
            "reviewer_id": "integration-test-reviewer",
            "job_id": self.job["job_id"],
            "source": self.job["source"],
            "resume_fingerprint": (
                self.orchestrator.application_agent
                .resume_fingerprint(self.resume)
            )
        }

    # INT-001: Real agent initialization

    def test_real_agent_initialization(self):

        self.assertIsInstance(
            self.orchestrator.notification_agent,
            NotificationAgent
        )

        self.assertIsInstance(
            self.orchestrator.application_agent,
            ApplicationSubmissionAgent
        )

        self.assertTrue(
            self.orchestrator.application_agent.dry_run
        )

    # INT-002: High-priority opportunity

    def test_high_priority_opportunity(self):

        result = self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        self.assertEqual(result["priority"], "HIGH")

        self.assertEqual(
            result["workflow_status"],
            "QUALIFIED"
        )

        self.assertEqual(
            result["application_status"],
            "AWAITING_RESUME_AND_APPROVAL"
        )

    # INT-003: Medium-priority opportunity

    def test_medium_priority_opportunity(self):

        job = deepcopy(self.job)

        job["annualized_min"] = MIN_ANNUAL_SALARY - 10000

        result = self.orchestrator.process_opportunity(
            job,
            self.match_result
        )

        self.assertEqual(result["priority"], "MEDIUM")

        self.assertEqual(
            result["workflow_status"],
            "REVIEW_REQUIRED"
        )

    # INT-004: Below-priority opportunity

    def test_below_priority_opportunity(self):

        job = deepcopy(self.job)
        job["remote_verified"] = False

        result = self.orchestrator.process_opportunity(
            job,
            self.match_result
        )

        self.assertEqual(result["priority"], "STANDARD")

        self.assertEqual(
            result["workflow_status"],
            "BELOW_PRIORITY_THRESHOLD"
        )

    # INT-005: Batch processing

    def test_batch_processing(self):

        second_job = deepcopy(self.job)
        second_job["job_id"] = "INT-JOB-002"

        results = self.orchestrator.process_job_batch([
            {
                "job": self.job,
                "match_result": self.match_result
            },
            {
                "job": second_job,
                "match_result": self.match_result
            }
        ])

        self.assertEqual(len(results), 2)

        for result in results:
            self.assertEqual(
                result["workflow_status"],
                "QUALIFIED"
            )

    # INT-006: Notification generation

    def test_notification_generation(self):

        result = self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        alert_types = {
            item["alert_type"]
            for item in result["notifications"]
        }

        self.assertIn("NEW_JOB_ALERT", alert_types)

        if ENABLE_SALARY_ALERTS:
            self.assertIn(
                "CONFIRMED_SALARY_ALERT",
                alert_types
            )

        for notification in result["notifications"]:
            self.assertEqual(
                notification["delivery_status"],
                "SIMULATED"
            )

    # INT-007: Missing job information

    def test_missing_job_information(self):

        job = deepcopy(self.job)
        del job["job_id"]

        result = self.orchestrator.process_opportunity(
            job,
            self.match_result
        )

        self.assertEqual(
            result["workflow_status"],
            "ERROR"
        )

        self.assertTrue(result["errors"])

    # INT-008: Workflow history

    def test_workflow_history(self):

        result = self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        self.assertEqual(
            len(self.orchestrator.workflow_history),
            1
        )

        self.assertEqual(
            self.orchestrator.workflow_history[0]["workflow_id"],
            result["workflow_id"]
        )

    # INT-009: Unauthorized application prevention

    def test_unauthorized_application(self):

        authorization = deepcopy(self.authorization)
        authorization["approved"] = False

        result = self.orchestrator.process_application(
            self.job,
            self.match_result,
            self.resume,
            authorization
        )

        application = result["application_result"]

        self.assertEqual(
            application["application_status"],
            "BLOCKED"
        )

        self.assertFalse(application["submitted"])

        self.assertIn(
            "Human authorization is required.",
            application["validation_errors"]
        )

    # INT-010: Authorized simulated application

    def test_authorized_application(self):

        result = self.orchestrator.process_application(
            self.job,
            self.match_result,
            self.resume,
            self.authorization
        )

        application = result["application_result"]

        self.assertEqual(
            application["application_status"],
            "SIMULATED_SUBMISSION"
        )

        self.assertFalse(application["submitted"])

        self.assertEqual(
            result["notification"]["alert_type"],
            "APPLICATION_STATUS_ALERT"
        )

    # INT-011: Dry-run safety

    def test_dry_run_safety(self):

        result = self.orchestrator.process_application(
            self.job,
            self.match_result,
            self.resume,
            self.authorization
        )

        self.assertEqual(
            result["execution_mode"],
            "SIMULATION"
        )

        self.assertTrue(
            result["application_result"]["dry_run"]
        )

        self.assertFalse(
            result["application_result"]["submitted"]
        )

    # INT-012: Workflow summary

    def test_workflow_summary(self):

        self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        summary = (
            self.orchestrator.generate_workflow_summary()
        )

        self.assertEqual(
            summary["total_jobs_processed"],
            1
        )

    # INT-013: Duplicate application prevention

    def test_duplicate_application_prevention(self):

        first = self.orchestrator.process_application(
            self.job,
            self.match_result,
            self.resume,
            self.authorization
        )

        self.assertEqual(
            first["application_result"]["application_status"],
            "SIMULATED_SUBMISSION"
        )

        second = self.orchestrator.process_application(
            self.job,
            self.match_result,
            self.resume,
            self.authorization
        )

        self.assertEqual(
            second["application_result"]["application_status"],
            "DUPLICATE"
        )

        self.assertFalse(
            second["application_result"]["submitted"]
        )

    # INT-014: Resume integrity protection

    def test_modified_resume_blocked(self):

        resume = deepcopy(self.resume)

        resume["professional_summary"] = (
            "Resume modified after authorization."
        )

        result = self.orchestrator.process_application(
            self.job,
            self.match_result,
            resume,
            self.authorization
        )

        application = result["application_result"]

        self.assertEqual(
            application["application_status"],
            "BLOCKED"
        )

        self.assertIn(
            "Authorization does not match resume version.",
            application["validation_errors"]
        )

    # INT-015: Audit trail verification

    def test_application_audit_trail(self):

        result = self.orchestrator.process_application(
            self.job,
            self.match_result,
            self.resume,
            self.authorization
        )

        audit = (
            self.orchestrator.application_agent
            .get_audit_trail()
        )

        self.assertTrue(audit)

        self.assertEqual(
            audit[-1]["status"],
            "SIMULATED_SUBMISSION"
        )

        self.assertEqual(
            audit[-1]["application_id"],
            result["application_result"]["application_id"]
        )

    # INT-016: Duplicate notification prevention

    def test_duplicate_notification_prevention(self):

        first = self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        self.assertTrue(first["notifications"])

        second = self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        self.assertEqual(
            len(second["notifications"]),
            0
        )


if __name__ == "__main__":
    unittest.main()
