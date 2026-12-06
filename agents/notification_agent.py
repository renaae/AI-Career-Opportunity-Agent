"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Notification & Salary Alert Agent
Version: 1.0

Purpose:
Generate personalized career opportunity alerts,
salary notifications, application status updates,
and daily job summaries.
"""

import json
import math
import uuid

from datetime import datetime, timezone

from agents.config import (
    MIN_ANNUAL_SALARY,
    MIN_MATCH_SCORE,
    ENABLE_SALARY_ALERTS
)


class NotificationAgent:

    def __init__(self):

        self.version = "1.0"
        self.minimum_salary = MIN_ANNUAL_SALARY
        self.minimum_match_score = MIN_MATCH_SCORE

        self.notifications = []
        self.sent_alerts = set()

        # Initial development mode
        self.dry_run = True

    # ==========================================
    # GENERATE TIMESTAMP
    # ==========================================

    def timestamp(self):

        return datetime.now(
            timezone.utc
        ).isoformat()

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
    # EVALUATE JOB OPPORTUNITY
    # ==========================================

    def evaluate_opportunity(
        self,
        job,
        match_result
    ):

        salary = job.get("annualized_min")
        salary_max = job.get("annualized_max")
        match_score = match_result.get("match_score")

        salary_verified = (
            job.get("salary_verified") is True
            and job.get("currency") == "USD"
            and job.get("compensation_type")
                == "base_salary"
        )

        confirmed_salary = (
            salary_verified
            and self.valid_number(salary)
            and salary >= self.minimum_salary
        )

        potential_salary = (
            salary_verified
            and self.valid_number(salary_max)
            and salary_max >= self.minimum_salary
            and not confirmed_salary
        )

        remote_eligible = (
            job.get("remote_verified") is True
            and job.get("geographic_eligible") is True
        )

        high_match = (
            self.valid_number(match_score)
            and 0 <= match_score <= 100
            and match_score >= self.minimum_match_score
            and match_result.get("qualified") is True
        )

        if (
            confirmed_salary
            and remote_eligible
            and high_match
        ):

            priority = "HIGH"

        elif (
            potential_salary
            and remote_eligible
            and high_match
        ):

            priority = "MEDIUM"

        else:

            priority = "STANDARD"

        return {

            "confirmed_salary_match": confirmed_salary,
            "potential_salary_match": potential_salary,
            "remote_eligible": remote_eligible,
            "high_job_match": high_match,
            "priority": priority

        }

    # ==========================================
    # CREATE NOTIFICATION
    # ==========================================

    def create_notification(
        self,
        alert_type,
        priority,
        subject,
        message,
        alert_key
    ):

        # Prevent duplicate alerts

        if alert_key in self.sent_alerts:

            return None

        notification = {

            "notification_id": str(uuid.uuid4()),
            "alert_type": alert_type,
            "priority": priority,
            "subject": subject,
            "message": message,
            "timestamp": self.timestamp(),
            "delivery_status": "SIMULATED",
            "agent_version": self.version

        }

        self.notifications.append(notification)

        self.sent_alerts.add(alert_key)

        return notification

    # ==========================================
    # GENERATE SALARY ALERT
    # ==========================================

    def generate_salary_alert(
        self,
        job,
        match_result
    ):

        if not ENABLE_SALARY_ALERTS:

            return None

        source = job.get("source")
        job_id = job.get("job_id")

        if not source or not job_id:

            return None

        evaluation = self.evaluate_opportunity(
            job,
            match_result
        )

        if evaluation["priority"] not in (
            "HIGH",
            "MEDIUM"
        ):

            return None

        title = job.get("title", "Unknown Position")
        company = job.get("company", "Unknown Company")

        salary = job.get("annualized_min")
        salary_max = job.get("annualized_max")

        if evaluation["confirmed_salary_match"]:

            salary_text = f"${salary:,.0f}+"

            alert_type = "CONFIRMED_SALARY_ALERT"

        else:

            salary_text = (
                f"Up to ${salary_max:,.0f}"
            )

            alert_type = "POTENTIAL_SALARY_ALERT"

        subject = (
            f"{evaluation['priority']} PRIORITY: "
            f"{title} at {company}"
        )

        message = {

            "job_title": title,
            "company": company,
            "salary": salary_text,
            "salary_threshold": self.minimum_salary,
            "employment_type": "Remote",
            "match_score": match_result.get("match_score"),
            "job_url": job.get("job_url"),
            "salary_confirmed": evaluation[
                "confirmed_salary_match"
            ],
            "recommended_action": (
                "Review opportunity and prepare application."
            )

        }

        alert_key = (
            f"{source}:{job_id}:{alert_type}"
        )

        return self.create_notification(
            alert_type,
            evaluation["priority"],
            subject,
            message,
            alert_key
        )

    # ==========================================
    # GENERATE NEW JOB ALERT
    # ==========================================

    def generate_new_job_alert(
        self,
        job,
        match_result
    ):

        source = job.get("source")
        job_id = job.get("job_id")

        if not source or not job_id:

            return None

        evaluation = self.evaluate_opportunity(
            job,
            match_result
        )

        if not (
            evaluation["remote_eligible"]
            and evaluation["high_job_match"]
        ):

            return None

        return self.create_notification(

            "NEW_JOB_ALERT",

            evaluation["priority"],

            f"New opportunity: {job.get('title')}",

            {
                "company": job.get("company"),
                "job_title": job.get("title"),
                "match_score": match_result.get("match_score"),
                "job_url": job.get("job_url"),
                "salary_confirmed": evaluation[
                    "confirmed_salary_match"
                ]
            },

            f"{source}:{job_id}:NEW_JOB_ALERT"

        )

    # ==========================================
    # APPLICATION STATUS ALERT
    # ==========================================

    def generate_application_alert(
        self,
        application
    ):

        application_id = application.get(
            "application_id"
        )

        status = application.get(
            "application_status",
            "UNKNOWN"
        )

        if not application_id:

            return None

        return self.create_notification(

            "APPLICATION_STATUS_ALERT",

            "STANDARD",

            f"Application update: {status}",

            {
                "application_id": application_id,
                "job_title": application.get("job_title"),
                "company": application.get("company"),
                "application_status": status,
                "submitted": application.get(
                    "submitted",
                    False
                )
            },

            f"{application_id}:{status}"

        )

    # ==========================================
    # GENERATE DAILY SUMMARY
    # ==========================================

    def generate_daily_summary(self):

        today = datetime.now(
            timezone.utc
        ).date().isoformat()

        daily_notifications = [

            item for item in self.notifications

            if item["timestamp"].startswith(today)

        ]

        return {

            "report_date": today,

            "total_notifications": len(
                daily_notifications
            ),

            "high_priority_alerts": sum(
                item["priority"] == "HIGH"
                for item in daily_notifications
            ),

            "confirmed_salary_alerts": sum(
                item["alert_type"]
                == "CONFIRMED_SALARY_ALERT"
                for item in daily_notifications
            ),

            "potential_salary_alerts": sum(
                item["alert_type"]
                == "POTENTIAL_SALARY_ALERT"
                for item in daily_notifications
            ),

            "application_updates": sum(
                item["alert_type"]
                == "APPLICATION_STATUS_ALERT"
                for item in daily_notifications
            ),

            "delivery_mode": "SIMULATION"

        }

    # ==========================================
    # NOTIFICATION HISTORY
    # ==========================================

    def get_notification_history(self):

        return [
            item.copy()
            for item in self.notifications
        ]


# ==============================================
# SYNTHETIC TEST SCENARIO
# ==============================================

if __name__ == "__main__":

    agent = NotificationAgent()

    job = {

        "job_id": "JOB-001",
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

    match_result = {

        "match_score": 96,
        "qualified": True

    }

    print("=" * 60)
    print("AI CAREER OPPORTUNITY AGENT")
    print("Notification & Salary Alert Agent")
    print("=" * 60)

    alert = agent.generate_salary_alert(
        job,
        match_result
    )

    print("\nSalary Alert:")

    print(json.dumps(alert, indent=4))

    print("\nNew Job Alert:")

    print(json.dumps(
        agent.generate_new_job_alert(
            job,
            match_result
        ),
        indent=4
    ))

    print("\nDuplicate Alert Test:")

    print(agent.generate_salary_alert(
        job,
        match_result
    ))

    print("\nDaily Job Summary:")

    print(json.dumps(
        agent.generate_daily_summary(),
        indent=4
    ))
