"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Salary Data Normalization Agent
Version: 1.0
"""

import re

from agents.config import MIN_ANNUAL_SALARY


class SalaryNormalizationAgent:

    def __init__(self):
        self.threshold = MIN_ANNUAL_SALARY
        self.annual_work_hours = 2080

    def normalize_salary(self, salary_raw):

        result = {
            "salary_raw": salary_raw,
            "salary_min": None,
            "salary_max": None,
            "currency": None,
            "compensation_type": None,
            "pay_period": None,
            "annualized_min": None,
            "annualized_max": None,
            "review_required": True,
            "reason": ""
        }

        if not salary_raw:
            result["reason"] = "Salary not disclosed."
            return result

        text = str(salary_raw).lower().strip()
        text = text.replace("–", "-").replace("—", "-")

        # Identify currency

        if re.search(r"\b(cad|aud|nzd|sgd|eur|gbp)\b|€|£|c\$|a\$", text):
            result["reason"] = "Unsupported currency."
            return result

        if re.search(r"\busd\b|us\$", text):
            result["currency"] = "USD"
        else:
            result["reason"] = "Currency requires verification."

        # Identify compensation type

        if re.search(
            r"total compensation|ote|bonus|equity|commission",
            text
        ):
            result["reason"] = "Base salary requires verification."
            return result

        if re.search(r"\bbase\s+(salary|pay)\b", text):
            result["compensation_type"] = "base_salary"

        # Identify pay period

        if re.search(r"hourly|per hour|/hour|/hr", text):
            result["pay_period"] = "hourly"
            multiplier = self.annual_work_hours

        elif re.search(r"monthly|per month|/month", text):
            result["pay_period"] = "monthly"
            multiplier = 12

        elif re.search(
            r"annual|yearly|per year|/year|/yr",
            text
        ):
            result["pay_period"] = "annual"
            multiplier = 1

        else:
            result["reason"] = "Pay period requires verification."
            return result

        # Extract numerical salary values

        pattern = (
            r"\$?\s*(\d[\d,]*(?:\.\d+)?)\s*(k)?"
        )

        matches = re.findall(pattern, text)

        values = []

        for number, suffix in matches:

            value = float(number.replace(",", ""))

            if suffix == "k":
                value *= 1000

            values.append(value)

        if not values or len(values) > 2:
            result["reason"] = "Salary range is ambiguous."
            return result

        if any(value <= 0 for value in values):
            result["reason"] = "Invalid salary value."
            return result

        if len(values) == 2:

            if values[0] > values[1]:
                result["reason"] = "Invalid salary range."
                return result

            if not re.search(r"-|\bto\b", text):
                result["reason"] = "Salary range requires review."
                return result

            result["salary_min"] = values[0]
            result["salary_max"] = values[1]

        elif re.search(r"up to|maximum", text):
            result["salary_max"] = values[0]

        elif re.search(r"starting|minimum|at least", text):
            result["salary_min"] = values[0]

        elif re.search(r"approximately|around|estimated|\+", text):
            result["reason"] = "Estimated or open-ended salary."
            return result

        else:
            result["salary_min"] = values[0]
            result["salary_max"] = values[0]

        # Calculate annualized compensation

        for field in ("min", "max"):

            value = result[f"salary_{field}"]

            if value is not None:
                result[f"annualized_{field}"] = (
                    value * multiplier
                )

        # Responsible AI validation

        if (
            result["currency"] == "USD"
            and result["compensation_type"] == "base_salary"
            and result["pay_period"] == "annual"
        ):
            result["review_required"] = False
            result["reason"] = (
                "Annual base salary normalized."
            )

        else:
            result["reason"] = (
                "Compensation requires human verification."
            )

        return result


# ==========================================
# SYNTHETIC TEST SCENARIOS
# ==========================================

if __name__ == "__main__":

    agent = SalaryNormalizationAgent()

    test_salaries = [
        "USD $220K-$280K annual base salary",
        "USD $180K-$250K annual base salary",
        "USD $150,000 annual base salary",
        "USD $100 per hour",
        "USD $20,000 per month",
        "Competitive salary",
        "USD $300K total compensation",
        "$250K per year"
    ]

    for salary in test_salaries:

        result = agent.normalize_salary(salary)

        print("\n" + "=" * 50)
        print("Published Salary:", salary)

        for key, value in result.items():
            print(f"{key}: {value}")
