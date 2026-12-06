"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Agent ID: AG-003
Component: Salary Intelligence Agent
Version: 1.0
"""

import math

from agents.config import (
    MIN_ANNUAL_SALARY,
    SALARY_CURRENCY,
    COMPENSATION_TYPE,
    ENABLE_SALARY_ALERTS,
    INCLUDE_POTENTIAL_SALARY_MATCHES
)


class SalaryIntelligenceAgent:

    def __init__(self):
        self.threshold = MIN_ANNUAL_SALARY

    def evaluate_salary(
        self,
        salary_min,
        salary_max,
        currency=None,
        compensation_type=None,
        pay_period=None
    ):
        """
        Evaluate published annual base salary.
        """

        result = {
            "salary_min": salary_min,
            "salary_max": salary_max,
            "currency": currency,
            "compensation_type": compensation_type,
            "pay_period": pay_period,
            "threshold": self.threshold,
            "classification": "UNKNOWN",
            "alert_required": False,
            "reason": ""
        }

        # Validate compensation information

        if currency != SALARY_CURRENCY:
            result["reason"] = (
                "Unsupported or unknown currency."
            )
            return result

        if compensation_type != COMPENSATION_TYPE:
            result["reason"] = (
                "Compensation type is not verified base salary."
            )
            return result

        if pay_period != "annual":
            result["reason"] = (
                "Annual compensation is not verified."
            )
            return result

        # Validate salary values

        for value in (salary_min, salary_max):
            if value is not None:
                if (
                    isinstance(value, bool)
                    or not isinstance(value, (int, float))
                    or not math.isfinite(value)
                    or value <= 0
                ):
                    result["reason"] = (
                        "Invalid salary value."
                    )
                    return result

        if salary_min is None and salary_max is None:
            result["reason"] = (
                "Salary information not disclosed."
            )
            return result

        if (
            salary_min is not None
            and salary_max is not None
            and salary_min > salary_max
        ):
            result["reason"] = "Invalid salary range."
            return result

        # Confirmed salary opportunity

        if (
            salary_min is not None
            and salary_min >= self.threshold
        ):
            result["classification"] = "CONFIRMED"
            result["alert_required"] = ENABLE_SALARY_ALERTS
            result["reason"] = (
                "Published minimum salary meets threshold."
            )

        # Potential salary opportunity

        elif (
            salary_max is not None
            and salary_max >= self.threshold
        ):
            result["classification"] = "POTENTIAL"
            result["alert_required"] = (
                ENABLE_SALARY_ALERTS
                and INCLUDE_POTENTIAL_SALARY_MATCHES
            )
            result["reason"] = (
                "Published maximum salary reaches threshold."
            )

        # Below salary threshold

        elif (
            salary_max is not None
            and salary_max < self.threshold
        ):
            result["classification"] = "BELOW_THRESHOLD"
            result["reason"] = (
                "Published maximum salary is below threshold."
            )

        else:
            result["reason"] = (
                "Insufficient salary information."
            )

        return result


# ==========================================
# SYNTHETIC TEST SCENARIOS
# ==========================================

if __name__ == "__main__":

    agent = SalaryIntelligenceAgent()

    test_jobs = [
        {
            "title": "Senior AI Product Manager",
            "minimum": 210000,
            "maximum": 250000
        },
        {
            "title": "AI Program Manager",
            "minimum": 180000,
            "maximum": 230000
        },
        {
            "title": "Security Project Manager",
            "minimum": 120000,
            "maximum": 180000
        },
        {
            "title": "AI Governance Program Manager",
            "minimum": None,
            "maximum": None
        },
        {
            "title": "Director of AI Transformation",
            "minimum": 200000,
            "maximum": 280000
        }
    ]

    for job in test_jobs:

        result = agent.evaluate_salary(
            job["minimum"],
            job["maximum"],
            currency="USD",
            compensation_type="base_salary",
            pay_period="annual"
        )

        print("\n" + "=" * 50)
        print("Job Title:", job["title"])
        print("Salary Minimum:", result["salary_min"])
        print("Salary Maximum:", result["salary_max"])
        print("Classification:", result["classification"])
        print("Alert Required:", result["alert_required"])
        print("Reason:", result["reason"])
