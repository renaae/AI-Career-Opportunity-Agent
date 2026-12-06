"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Job Matching Agent
Version: 1.0
"""

from agents.config import (
    MIN_MATCH_SCORE,
    MATCHING_WEIGHTS
)


class JobMatchingAgent:

    def __init__(self):

        self.minimum_score = MIN_MATCH_SCORE
        self.weights = MATCHING_WEIGHTS

    # ==========================================
    # NORMALIZE COMPETENCY DATA
    # ==========================================

    def normalize_items(self, items):

        if not isinstance(items, (list, tuple, set)):
            return set()

        return {
            " ".join(item.lower().split())
            for item in items
            if isinstance(item, str) and item.strip()
        }

    # ==========================================
    # EVALUATE CANDIDATE COMPETENCIES
    # ==========================================

    def evaluate_match(
        self,
        candidate_profile,
        job_requirements
    ):

        result = {
            "match_score": None,
            "classification": "UNKNOWN",
            "qualified": False,
            "review_required": True,
            "matched_skills": {},
            "missing_skills": {},
            "category_scores": {},
            "unassessed_categories": [],
            "missing_mandatory_requirements": [],
            "assessment_coverage": 0,
            "reason": ""
        }

        total_score = 0
        assessed_weight = 0

        for category, weight in self.weights.items():

            candidate_items = self.normalize_items(
                candidate_profile.get(category, [])
            )

            required_items = self.normalize_items(
                job_requirements.get(category, [])
            )

            if not required_items:

                result["unassessed_categories"].append(
                    category
                )

                continue

            matched = candidate_items & required_items
            missing = required_items - candidate_items

            category_score = (
                len(matched) / len(required_items)
            ) * 100

            weighted_score = (
                category_score / 100
            ) * weight

            total_score += weighted_score
            assessed_weight += weight

            result["matched_skills"][category] = (
                sorted(matched)
            )

            result["missing_skills"][category] = (
                sorted(missing)
            )

            result["category_scores"][category] = (
                round(category_score, 2)
            )

        # ======================================
        # VALIDATE ASSESSMENT COVERAGE
        # ======================================

        result["assessment_coverage"] = round(
            assessed_weight / sum(self.weights.values())
            * 100, 2
        )

        if assessed_weight == 0:

            result["reason"] = (
                "Insufficient job requirements."
            )

            return result

        final_score = (
            total_score / assessed_weight
        ) * 100

        result["match_score"] = round(final_score, 2)

        # ======================================
        # CLASSIFY MATCH SCORE
        # ======================================

        if final_score >= self.minimum_score:

            result["classification"] = "STRONG_MATCH"

        elif final_score >= 70:

            result["classification"] = "GOOD_MATCH"

        elif final_score >= 50:

            result["classification"] = "PARTIAL_MATCH"

        else:

            result["classification"] = "LOW_MATCH"

        # ======================================
        # CHECK MANDATORY REQUIREMENTS
        # ======================================

        mandatory = self.normalize_items(
            job_requirements.get(
                "mandatory_requirements", []
            )
        )

        candidate_evidence = set()

        for category in self.weights:

            candidate_evidence.update(
                self.normalize_items(
                    candidate_profile.get(category, [])
                )
            )

        missing_mandatory = (
            mandatory - candidate_evidence
        )

        result["missing_mandatory_requirements"] = (
            sorted(missing_mandatory)
        )

        # ======================================
        # RESPONSIBLE AI GOVERNANCE
        # ======================================

        result["qualified"] = (
            final_score >= self.minimum_score
            and result["assessment_coverage"] == 100
            and not missing_mandatory
        )

        if result["qualified"]:

            result["reason"] = (
                "Candidate meets initial matching criteria. "
                "Human authorization is still required."
            )

        elif missing_mandatory:

            result["reason"] = (
                "Mandatory qualifications require review."
            )

        elif result["assessment_coverage"] < 100:

            result["reason"] = (
                "Incomplete assessment coverage."
            )

        else:

            result["reason"] = (
                "Candidate is below the target match score."
            )

        return result


# ==========================================
# SYNTHETIC TEST SCENARIO
# ==========================================

if __name__ == "__main__":

    agent = JobMatchingAgent()

    # Example data only.
    # Do not store private resumes in public GitHub.

    candidate_profile = {

        "technical_skills": [
            "Artificial Intelligence",
            "Machine Learning",
            "Python",
            "Azure",
            "Cybersecurity",
            "REST APIs"
        ],

        "professional_experience": [
            "Product Management",
            "Technical Program Management",
            "Project Management"
        ],

        "leadership_experience": [
            "Stakeholder Management",
            "Cross-functional Leadership",
            "AI Transformation"
        ],

        "industry_knowledge": [
            "Manufacturing",
            "Healthcare",
            "Cybersecurity"
        ],

        "education_certifications": [
            "MS Project Management",
            "MS Technology Management",
            "AI Product Management Certificate"
        ],

        "transferable_skills": [
            "Risk Management",
            "Agile",
            "Scrum",
            "Process Improvement"
        ]
    }

    job_requirements = {

        "technical_skills": [
            "Artificial Intelligence",
            "Machine Learning",
            "Python",
            "Azure",
            "MLOps"
        ],

        "professional_experience": [
            "Product Management",
            "Technical Program Management"
        ],

        "leadership_experience": [
            "Stakeholder Management",
            "Cross-functional Leadership"
        ],

        "industry_knowledge": [
            "Manufacturing"
        ],

        "education_certifications": [
            "MS Technology Management"
        ],

        "transferable_skills": [
            "Agile",
            "Risk Management"
        ],

        "mandatory_requirements": [
            "Artificial Intelligence",
            "Product Management"
        ]
    }

    result = agent.evaluate_match(
        candidate_profile,
        job_requirements
    )

    print("=" * 60)
    print("AI CAREER OPPORTUNITY AGENT")
    print("Job Matching Agent")
    print("=" * 60)

    for key, value in result.items():

        print(f"{key}: {value}")
