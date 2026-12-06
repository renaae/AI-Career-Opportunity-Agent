"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Application Submission Agent
Version: 1.0

Purpose:
Evaluate application eligibility, enforce authorization,
prevent duplicate applications, and support controlled
application submission.
"""

import hashlib
import json
import math
import uuid

from datetime import datetime, timezone

from agents.config import (
    MIN_ANNUAL_SALARY,
    MIN_MATCH_SCORE
)


class ApplicationSubmissionAgent:

    def __init__(self):

        self.version = "1.0"
        self.minimum_salary = MIN_ANNUAL_SALARY
        self.minimum_match_score = MIN_MATCH_SCORE

        # Initial development uses simulation only.
        self.dry_run = True

        # Temporary in-memory storage.
        self.application_history = {}
        self.audit_trail = []

    # ==========================================
    # GENERATE TIMESTAMP
    # ==========================================

    def timestamp(self):

        return datetime.now(
            timezone.utc
        ).isoformat()

    # ==========================================
    # GENERATE APPLICATION IDENTIFIER
    # ==========================================

    def generate_application_key(
        self,
        job
    ):

        source = str(
            job.get("source", "")
        ).strip().lower()

        job_id = str(
            job.get("job_id", "")
        ).strip()

        if not source or not job_id:
            raise ValueError(
                "Job source and job ID are required."
            )

        identifier = f"{source}:{job_id}"

        return hashlib.sha256(
            identifier.encode("utf-8")
        ).hexdigest()

    # ==========================================
    # GENERATE RESUME FINGERPRINT
    # ==========================================

    def resume_fingerprint(self, resume):

        content = json.dumps(
            resume,
            sort_keys=True,
            ensure_ascii=False
        )

        return hashlib.sha256(
            content.encode("utf-8")
        ).hexdigest()

    # ==========================================
    # VALIDATE NUMERIC VALUES
    # ==========================================

    def valid_number(self, value):

        return (
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            and math.isfinite(value)
        )

    # ==========================================
    # VALIDATE APPLICATION ELIGIBILITY
    # ==========================================

    def validate_application(
        self,
        job,
        match_result,
        resume,
        authorization
    ):

        reasons = []

        # Salary validation

        salary = job.get("annualized_min")

        if (
            not self.valid_number(salary)
            or salary < self.minimum_salary
            or job.get("salary_verified") is not True
            or job.get("currency") != "USD"
            or job.get("compensation_type")
                != "base_salary"
        ):

            reasons.append(
                "Confirmed salary criteria not met."
            )

        # Remote employment validation

        if job.get("remote_verified") is not True:

            reasons.append(
                "Remote employment is not verified."
            )

        if job.get("geographic_eligible") is not True:

            reasons.append(
                "Geographic eligibility is not verified."
            )

        # Candidate matching validation

        score = match_result.get("match_score")

        if (
            not self.valid_number(score)
            or not 0 <= score <= 100
            or score < self.minimum_match_score
            or match_result.get("qualified") is not True
        ):

            reasons.append(
                "Job matching criteria not met."
            )

        # Resume validation

        if resume.get("approved_for_submission") is not True:

            reasons.append(
                "Resume has not been approved."
            )

        if not resume.get("professional_summary"):

            reasons.append(
                "Resume content is incomplete."
            )

        # Verify resume is intended for this job

        if (
            resume.get("target_position") != job.get("title")
            or resume.get("target_company") != job.get("company")
        ):

            reasons.append(
                "Resume does not match the target job."
            )

        # Human authorization

        if authorization.get("approved") is not True:

            reasons.append(
                "Human authorization is required."
            )

        if not authorization.get("reviewer_id"):

            reasons.append(
                "Reviewer identity is missing."
            )

        if authorization.get("job_id") != job.get("job_id"):

            reasons.append(
                "Authorization does not match job ID."
            )

        if authorization.get("source") != job.get("source"):

            reasons.append(
                "Authorization does not match job source."
            )

        if (
            authorization.get("resume_fingerprint")
            != self.resume_fingerprint(resume)
        ):

            reasons.append(
                "Authorization does not match resume version."
            )

        return {
            "eligible": len(reasons) == 0,
            "validation_errors": reasons
        }

    # ==========================================
    # CREATE AUDIT RECORD
    # ==========================================

    def create_audit_record(
        self,
        application_id,
        job,
        status,
        reason
    ):

        record = {

            "application_id": application_id,
            "job_id": job.get("job_id"),
            "source": job.get("source"),
            "job_title": job.get("title"),
            "company": job.get("company"),
            "status": status,
            "reason": reason,
            "timestamp": self.timestamp(),
            "agent_version": self.version

        }

        self.audit_trail.append(record)

        return record

    # ==========================================
    # PROCESS APPLICATION
    # ==========================================

    def submit_application(
        self,
        job,
        match_result,
        resume,
        authorization
    ):

        application_id = str(uuid.uuid4())

        result = {

            "application_id": application_id,
            "job_title": job.get("title"),
            "company": job.get("company"),
            "application_status": "PENDING",
            "submitted": False,
            "dry_run": self.dry_run,
            "validation_errors": [],
            "timestamp": self.timestamp()

        }

        # Generate duplicate prevention key

        try:

            application_key = (
                self.generate_application_key(job)
            )

        except ValueError as error:

            result["application_status"] = "BLOCKED"

            result["validation_errors"] = [
                str(error)
            ]

            self.create_audit_record(
                application_id,
                job,
                "BLOCKED",
                str(error)
            )

            return result

        # Check for duplicate application

        if application_key in self.application_history:

            result["application_status"] = "DUPLICATE"

            self.create_audit_record(
                application_id,
                job,
                "DUPLICATE",
                "Application already processed."
            )

            return result

        # Validate application

        validation = self.validate_application(
            job,
            match_result,
            resume,
            authorization
        )

        if not validation["eligible"]:

            result["application_status"] = "BLOCKED"

            result["validation_errors"] = (
                validation["validation_errors"]
            )

            self.create_audit_record(
                application_id,
                job,
                "BLOCKED",
                "; ".join(
                    validation["validation_errors"]
                )
            )

            return result

        # ======================================
        # SAFE DEVELOPMENT MODE
        # ======================================

        if self.dry_run:

            result["application_status"] = (
                "SIMULATED_SUBMISSION"
            )

            self.application_history[
                application_key
            ] = result.copy()

            self.create_audit_record(
                application_id,
                job,
                "SIMULATED_SUBMISSION",
                "Application passed eligibility checks. "
                "No external submission occurred."
            )

            return result

        # ======================================
        # FUTURE AUTHORIZED API INTEGRATION
        # ======================================

        result["application_status"] = (
            "INTEGRATION_REQUIRED"
        )

        self.create_audit_record(
            application_id,
            job,
            "INTEGRATION_REQUIRED",
            "Authorized employment API is not configured."
        )

        return result

    # ==========================================
    # APPLICATION HISTORY
    # ==========================================

    def get_application_history(self):

        return [
            record.copy()
            for record in self.application_history.values()
        ]

    # ==========================================
    # AUDIT TRAIL
    # ==========================================

    def get_audit_trail(self):

        return [
            record.copy()
            for record in self.audit_trail
        ]


# ==========================================
# SYNTHETIC TEST SCENARIO
# ==========================================

if __name__ == "__main__":

    agent = ApplicationSubmissionAgent()

    job = {

        "job_id": "JOB-001",
        "source": "synthetic_test",
        "title": "Senior AI Product Manager",
        "company": "Example AI Company",
        "annualized_min": 220000,
        "annualized_max": 280000,
        "currency": "USD",
        "compensation_type": "base_salary",
        "salary_verified": True,
        "remote_verified": True,
        "geographic_eligible": True

    }

    match_result = {

        "match_score": 94,
        "qualified": True

    }

    resume = {

        "target_position": "Senior AI Product Manager",
        "target_company": "Example AI Company",
        "professional_summary": (
            "Synthetic candidate with AI product "
            "management experience."
        ),
        "resume_status": "APPROVED",
        "approved_for_submission": True

    }

    authorization = {

        "approved": True,
        "reviewer_id": "synthetic-reviewer",
        "job_id": "JOB-001",
        "source": "synthetic_test",
        "resume_fingerprint": (
            agent.resume_fingerprint(resume)
        )

    }

    result = agent.submit_application(
        job,
        match_result,
        resume,
        authorization
    )

    print("=" * 60)
    print("AI CAREER OPPORTUNITY AGENT")
    print("Application Submission Agent")
    print("=" * 60)

    print(json.dumps(result, indent=4))

    # Test duplicate prevention

    duplicate = agent.submit_application(
        job,
        match_result,
        resume,
        authorization
    )

    print("\nDuplicate Application Test:")
    print(json.dumps(duplicate, indent=4))

    # Test missing authorization

    blocked = agent.submit_application(
        {**job, "job_id": "JOB-002"},
        match_result,
        resume,
        {"approved": False}
    )

    print("\nUnauthorized Application Test:")
    print(json.dumps(blocked, indent=4))

    # Display audit trail

    print("\nApplication Audit Trail:")

    print(json.dumps(
        agent.get_audit_trail(),
        indent=4
    ))
