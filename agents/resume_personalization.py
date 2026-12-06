"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Resume Personalization Agent
Version: 1.0

Purpose:
Personalize resume content using verified candidate
qualifications and employer requirements.
"""

import re
from datetime import datetime, timezone


class ResumePersonalizationAgent:

    def __init__(self):

        self.version = "1.0"
        self.human_review_required = True

    # ==========================================
    # NORMALIZE TEXT
    # ==========================================

    def normalize_text(self, text):

        return " ".join(str(text).lower().split())

    def contains_keyword(self, text, keyword):

        pattern = (
            r"(?<!\w)"
            + re.escape(self.normalize_text(keyword))
            + r"(?!\w)"
        )

        return bool(
            re.search(
                pattern,
                self.normalize_text(text)
            )
        )

    # ==========================================
    # MATCH VERIFIED SKILLS
    # ==========================================

    def match_skills(
        self,
        candidate_skills,
        required_skills
    ):

        verified = {
            self.normalize_text(skill): skill
            for skill in candidate_skills
            if isinstance(skill, str) and skill.strip()
        }

        required = {
            self.normalize_text(skill): skill
            for skill in required_skills
            if isinstance(skill, str) and skill.strip()
        }

        matched = []
        missing = []

        for normalized, original in required.items():

            if normalized in verified:
                matched.append(verified[normalized])

            else:
                missing.append(original)

        return matched, missing

    # ==========================================
    # PRIORITIZE PROFESSIONAL EXPERIENCE
    # ==========================================

    def rank_experience(
        self,
        experience,
        required_skills
    ):

        ranked = []

        for item in experience:

            if item.get("verified") is not True:
                continue

            description = item.get(
                "description", ""
            )

            matched_keywords = [
                skill
                for skill in required_skills
                if self.contains_keyword(
                    description, skill
                )
            ]

            ranked.append({

                "role": item.get("role", ""),
                "company": item.get("company", ""),
                "dates": item.get("dates", ""),
                "description": description,
                "matched_keywords": matched_keywords,
                "relevance_score": len(
                    matched_keywords
                )
            })

        return sorted(
            ranked,
            key=lambda item: item["relevance_score"],
            reverse=True
        )

    # ==========================================
    # SELECT VERIFIED ACHIEVEMENTS
    # ==========================================

    def select_achievements(
        self,
        achievements,
        required_skills
    ):

        selected = []

        for item in achievements:

            if item.get("verified") is not True:
                continue

            statement = item.get("statement", "")

            matches = [
                skill
                for skill in required_skills
                if self.contains_keyword(
                    statement, skill
                )
            ]

            if matches:

                selected.append({

                    "statement": statement,
                    "source": item.get("source", ""),
                    "matched_keywords": matches,
                    "relevance_score": len(matches)

                })

        return sorted(
            selected,
            key=lambda item: item["relevance_score"],
            reverse=True
        )

    # ==========================================
    # GENERATE PROFESSIONAL SUMMARY
    # ==========================================

    def generate_summary(
        self,
        candidate_profile,
        matched_skills
    ):

        base_summary = candidate_profile.get(
            "verified_summary", ""
        )

        if not matched_skills:
            return base_summary

        skills_text = ", ".join(
            matched_skills[:6]
        )

        return (
            f"{base_summary} "
            f"Relevant competencies include "
            f"{skills_text}."
        ).strip()

    # ==========================================
    # PERSONALIZE RESUME
    # ==========================================

    def personalize_resume(
        self,
        candidate_profile,
        job_description
    ):

        required_skills = job_description.get(
            "required_skills", []
        )

        matched, missing = self.match_skills(

            candidate_profile.get(
                "verified_skills", []
            ),

            required_skills

        )

        experience = self.rank_experience(

            candidate_profile.get(
                "experience", []
            ),

            matched

        )

        achievements = self.select_achievements(

            candidate_profile.get(
                "achievements", []
            ),

            matched

        )

        summary = self.generate_summary(
            candidate_profile,
            matched
        )

        total_requirements = len({

            self.normalize_text(skill)

            for skill in required_skills

            if isinstance(skill, str)
            and skill.strip()

        })

        keyword_coverage = (

            round(
                len(matched)
                / total_requirements * 100,
                2
            )

            if total_requirements else None

        )

        # ======================================
        # RESPONSIBLE AI GOVERNANCE
        # ======================================

        result = {

            "target_position": job_description.get(
                "title", ""
            ),

            "target_company": job_description.get(
                "company", ""
            ),

            "professional_summary": summary,

            "matched_skills": matched,

            "missing_skills": missing,

            "prioritized_experience": experience,

            "selected_achievements": achievements,

            "education": candidate_profile.get(
                "verified_education", []
            ),

            "certifications": candidate_profile.get(
                "verified_certifications", []
            ),

            "keyword_coverage": keyword_coverage,

            "resume_status": "DRAFT",

            "human_review_required": True,

            "approved_for_submission": False,

            "governance_status": (
                "PENDING_HUMAN_VALIDATION"
            ),

            "generated_at": datetime.now(
                timezone.utc
            ).isoformat(),

            "agent_version": self.version

        }

        return result


# ==========================================
# SYNTHETIC TEST SCENARIO
# ==========================================

if __name__ == "__main__":

    agent = ResumePersonalizationAgent()

    # Demonstration data only.
    # Never store private resumes in public GitHub.

    candidate_profile = {

        "verified_summary": (
            "Technology professional with experience "
            "in technical program management, "
            "AI transformation, cloud computing "
            "and cybersecurity."
        ),

        "verified_skills": [

            "Artificial Intelligence",
            "Machine Learning",
            "Product Management",
            "Technical Program Management",
            "Cybersecurity",
            "Azure",
            "Python",
            "Agile",
            "Risk Management"

        ],

        "experience": [

            {

                "role": "AI Program Manager",
                "company": "Example Organization",
                "dates": "2025 - Present",

                "description": (
                    "Led Artificial Intelligence "
                    "initiatives, Product Management "
                    "and Risk Management activities."
                ),

                "verified": True

            },

            {

                "role": "Security Program Manager",
                "company": "Example Technology Company",
                "dates": "2022 - 2024",

                "description": (
                    "Managed Cybersecurity programs "
                    "and Technical Program Management "
                    "initiatives."
                ),

                "verified": True

            }

        ],

        "achievements": [

            {

                "statement": (
                    "Reduced Cybersecurity "
                    "vulnerabilities by 40%."
                ),

                "source": "Synthetic example",
                "verified": True

            },

            {

                "statement": (
                    "Improved Artificial Intelligence "
                    "workflow efficiency by 25%."
                ),

                "source": "Synthetic example",
                "verified": True

            }

        ],

        "verified_education": [

            "MS Project Management",
            "MS Technology Management"

        ],

        "verified_certifications": [

            "AI Product Management Certificate"

        ]

    }

    job_description = {

        "title": "Senior AI Product Manager",

        "company": "Example AI Company",

        "required_skills": [

            "Artificial Intelligence",
            "Machine Learning",
            "Product Management",
            "Python",
            "Risk Management",
            "MLOps"

        ]

    }

    result = agent.personalize_resume(

        candidate_profile,
        job_description

    )

    print("=" * 60)
    print("AI CAREER OPPORTUNITY AGENT")
    print("Resume Personalization Agent")
    print("=" * 60)

    for key, value in result.items():

        print(f"{key}: {value}")
