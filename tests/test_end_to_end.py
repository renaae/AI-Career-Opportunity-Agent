"""
AI Career Opportunity Agent
An Obtainable AI(TM) Product Initiative

Product Owner: Rena Cummings
Component: Automated End-to-End Testing
Version: 1.0

Purpose:
Validate the complete simulated opportunity-to-application
workflow, including human authorization, resume integrity,
duplicate prevention, notifications, and auditability.
"""

import unittest
from copy import deepcopy

from agents.orchestrator import (
    CareerOpportunityOrchestrator
)

from agents.config import (
    MIN_ANNUAL_SALARY,
    ENABLE_SALARY_ALERTS
)


class TestEndToEndWorkflow(unittest.TestCase):

    def setUp(self):

        self.orchestrator = CareerOpportunityOrchestrator()

        self.assertTrue(
            self.orchestrator.application_agent.dry_run,
            "End-to-end testing requires dry-run mode."
        )

        self.job = {
            "job_id": "E2E-JOB-001",
            "source": "synthetic_end_to_end",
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
            "reviewer_id": "e2e-test-reviewer",
            "job_id": self.job["job_id"],
            "source": self.job["source"],
            "resume_fingerprint": (
                self.orchestrator.application_agent
                .resume_fingerprint(self.resume)
            )
        }

    def evaluate_qualified_opportunity(self):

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

        return result

    def process_approved_application(self):

        return self.orchestrator.process_application(
            self.job,
            self.match_result,
            self.resume,
            self.authorization
        )

    # E2E-001: Complete qualified application workflow

    def test_complete_application_workflow(self):

        opportunity = self.evaluate_qualified_opportunity()

        self.assertEqual(
            opportunity["priority"],
            "HIGH"
        )

        alert_types = {
            item["alert_type"]
            for item in opportunity["notifications"]
        }

        self.assertIn("NEW_JOB_ALERT", alert_types)

        if ENABLE_SALARY_ALERTS:
            self.assertIn(
                "CONFIRMED_SALARY_ALERT",
                alert_types
            )

        for notification in opportunity["notifications"]:
            self.assertEqual(
                notification["delivery_status"],
                "SIMULATED"
            )

        result = self.process_approved_application()

        application = result["application_result"]

        self.assertEqual(
            application["application_status"],
            "SIMULATED_SUBMISSION"
        )

        self.assertEqual(
            result["execution_mode"],
            "SIMULATION"
        )

        self.assertTrue(application["dry_run"])
        self.assertFalse(application["submitted"])

        self.assertEqual(
            result["notification"]["alert_type"],
            "APPLICATION_STATUS_ALERT"
        )

        audit = (
            self.orchestrator.application_agent
            .get_audit_trail()
        )

        self.assertTrue(audit)

        self.assertEqual(
            audit[-1]["application_id"],
            application["application_id"]
        )

    # E2E-002: Human authorization denied

    def test_human_authorization_denied(self):

        self.evaluate_qualified_opportunity()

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

    # E2E-003: Resume modified after approval

    def test_resume_integrity_workflow(self):

        self.evaluate_qualified_opportunity()

        modified_resume = deepcopy(self.resume)

        modified_resume["professional_summary"] = (
            "Resume changed after human approval."
        )

        result = self.orchestrator.process_application(
            self.job,
            self.match_result,
            modified_resume,
            self.authorization
        )

        application = result["application_result"]

        self.assertEqual(
            application["application_status"],
            "BLOCKED"
        )

        self.assertFalse(application["submitted"])

        self.assertIn(
            "Authorization does not match resume version.",
            application["validation_errors"]
        )

    # E2E-004: Duplicate application prevention

    def test_duplicate_application_workflow(self):

        self.evaluate_qualified_opportunity()

        first = self.process_approved_application()

        self.assertEqual(
            first["application_result"]["application_status"],
            "SIMULATED_SUBMISSION"
        )

        self.assertFalse(
            first["application_result"]["submitted"]
        )

        second = self.process_approved_application()

        self.assertEqual(
            second["application_result"]["application_status"],
            "DUPLICATE"
        )

        self.assertFalse(
            second["application_result"]["submitted"]
        )

    # E2E-005: Salary below threshold

    def test_salary_threshold_workflow(self):

        job = deepcopy(self.job)

        job["annualized_min"] = (
            MIN_ANNUAL_SALARY - 10000
        )

        result = self.orchestrator.process_opportunity(
            job,
            self.match_result
        )

        self.assertEqual(
            result["priority"],
            "MEDIUM"
        )

        self.assertEqual(
            result["workflow_status"],
            "REVIEW_REQUIRED"
        )

    # E2E-006: Remote employment verification

    def test_remote_verification_workflow(self):

        job = deepcopy(self.job)
        job["remote_verified"] = False

        result = self.orchestrator.process_opportunity(
            job,
            self.match_result
        )

        self.assertEqual(
            result["priority"],
            "STANDARD"
        )

        self.assertEqual(
            result["workflow_status"],
            "BELOW_PRIORITY_THRESHOLD"
        )

    # E2E-007: Missing job information

    def test_invalid_job_workflow(self):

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

    # E2E-008: Multiple job opportunity processing

    def test_multiple_opportunity_workflow(self):

        second_job = deepcopy(self.job)
        second_job["job_id"] = "E2E-JOB-002"

        second_job["annualized_min"] = (
            MIN_ANNUAL_SALARY - 10000
        )

        third_job = deepcopy(self.job)
        third_job["job_id"] = "E2E-JOB-003"
        third_job["remote_verified"] = False

        results = self.orchestrator.process_job_batch([
            {
                "job": self.job,
                "match_result": self.match_result
            },
            {
                "job": second_job,
                "match_result": self.match_result
            },
            {
                "job": third_job,
                "match_result": self.match_result
            }
        ])

        self.assertEqual(len(results), 3)

        statuses = [
            result["workflow_status"]
            for result in results
        ]

        self.assertCountEqual(
            statuses,
            [
                "QUALIFIED",
                "REVIEW_REQUIRED",
                "BELOW_PRIORITY_THRESHOLD"
            ]
        )

    # E2E-009: Notification duplication prevention

    def test_notification_governance_workflow(self):

        first = self.evaluate_qualified_opportunity()

        self.assertTrue(first["notifications"])

        for notification in first["notifications"]:
            self.assertEqual(
                notification["delivery_status"],
                "SIMULATED"
            )

        second = self.orchestrator.process_opportunity(
            self.job,
            self.match_result
        )

        self.assertEqual(
            len(second["notifications"]),
            0
        )

    # E2E-010: Workflow history and audit traceability

    def test_workflow_audit_traceability(self):

        opportunity = self.evaluate_qualified_opportunity()

        history = self.orchestrator.workflow_history

        self.assertEqual(len(history), 1)

        self.assertEqual(
            history[0]["workflow_id"],
            opportunity["workflow_id"]
        )

        summary = (
            self.orchestrator.generate_workflow_summary()
        )

        self.assertEqual(
            summary["total_jobs_processed"],
            1
        )

        result = self.process_approved_application()

        application = result["application_result"]

        self.assertEqual(
            application["application_status"],
            "SIMULATED_SUBMISSION"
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
            application["application_id"]
        )

        self.assertFalse(application["submitted"])


if __name__ == "__main__":
    unittest.main()
