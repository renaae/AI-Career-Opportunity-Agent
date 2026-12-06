"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Candidate Skills Profile
Version: 1.0

Purpose:
Provide structured professional competencies,
education, certifications, career preferences,
and portfolio experience for job matching.

Public Portfolio Version
"""

import json
import os
from copy import deepcopy


CANDIDATE_PROFILE = {

    "profile_id": "DEMO-001",

    "profile_type": "professional_portfolio",

    "professional_headline": (
        "AI Product Management | "
        "Technical Program Management | "
        "Cybersecurity | AI Governance"
    ),

    # ==========================================
    # TARGET CAREER POSITIONS
    # ==========================================

    "target_positions": [

        "AI Product Manager",
        "Senior AI Product Manager",
        "Principal AI Product Manager",
        "AI Program Manager",
        "AI Transformation Program Manager",
        "AI Machine Learning Product Manager",
        "Technical Product Manager AI",
        "Senior Technical Program Manager",
        "Cybersecurity Program Manager",
        "Security Project Manager",
        "AI Security Program Manager",
        "Responsible AI Program Manager",
        "AI Governance Program Manager",
        "Director of AI Transformation",
        "Director of Technical Program Management",
        "Director of Cybersecurity Programs"

    ],

    # ==========================================
    # CAREER PREFERENCES
    # ==========================================

    "career_preferences": {

        "minimum_annual_salary": 200000,
        "currency": "USD",
        "compensation_type": "base_salary",

        "remote_preferred": True,
        "remote_required": True,

        "country": "United States",

        "eligible_state": "Washington",

        "leadership_preferred": True,

        "employment_types": [
            "Full-time",
            "Contract",
            "Consulting"
        ],

        "minimum_match_score": 85

    },

    # ==========================================
    # AI PRODUCT MANAGEMENT
    # ==========================================

    "ai_product_management": [

        "Product Vision",
        "Product Strategy",
        "Product Roadmaps",
        "Product Requirements",
        "Customer Discovery",
        "Market Research",
        "Competitive Analysis",
        "Customer Personas",
        "MVP Development",
        "Feature Prioritization",
        "Product Lifecycle Management",
        "North Star Metrics",
        "KPI Development",
        "Customer Value Validation",
        "Product Governance"

    ],

    # ==========================================
    # ARTIFICIAL INTELLIGENCE
    # ==========================================

    "artificial_intelligence": [

        "Agentic AI",
        "Multi-Agent Systems",
        "Generative AI",
        "Retrieval Augmented Generation",
        "Knowledge Bases",
        "Large Language Models",
        "Prompt Engineering",
        "AI Workflow Automation",
        "AI Risk Assessment",
        "AI Model Evaluation",
        "AI Application Development"

    ],

    # ==========================================
    # MACHINE LEARNING
    # ==========================================

    "machine_learning": [

        "Python",
        "Scikit-learn",
        "Linear Regression",
        "Predictive Analytics",
        "Supervised Learning",
        "Unsupervised Learning",
        "Model Training",
        "Model Evaluation",
        "Feature Engineering",
        "Data Preprocessing",
        "Azure Machine Learning",
        "Jupyter Notebook"

    ],

    # ==========================================
    # CYBERSECURITY
    # ==========================================

    "cybersecurity": [

        "Security Operations",
        "Incident Response",
        "Threat Detection",
        "Vulnerability Management",
        "Security Information and Event Management",
        "Identity and Access Management",
        "Privileged Identity Management",
        "Cloud Security",
        "Security Automation",
        "Governance Risk and Compliance",
        "Security Risk Management",
        "Microsoft Sentinel",
        "Microsoft Defender",
        "Microsoft Entra ID",
        "Microsoft Intune",
        "Rapid7",
        "CrowdStrike"

    ],

    # ==========================================
    # CLOUD COMPUTING
    # ==========================================

    "cloud_computing": [

        "Microsoft Azure",
        "Amazon Web Services",
        "Snowflake",
        "Cloud Migration",
        "Cloud Architecture",
        "Azure Policy",
        "Azure ExpressRoute",
        "Azure Private Link",
        "Cloud Governance",
        "Cloud Security",
        "DevOps",
        "CI/CD"

    ],

    # ==========================================
    # RESPONSIBLE AI
    # ==========================================

    "responsible_ai": [

        "AI Governance",
        "AI Safety",
        "Human-in-the-Loop",
        "AI Risk Management",
        "Audit Trails",
        "Data Privacy",
        "Data Protection",
        "Access Controls",
        "AI Transparency",
        "AI Accountability",
        "Prompt Injection Risk",
        "Model Manipulation Risk",
        "Data Integrity",
        "Responsible AI Controls"

    ],

    # ==========================================
    # PROGRAM MANAGEMENT
    # ==========================================

    "program_management": [

        "Technical Program Management",
        "Project Management",
        "Portfolio Management",
        "Cross-Functional Leadership",
        "Stakeholder Management",
        "Strategic Planning",
        "Risk Management",
        "Budget Management",
        "Resource Planning",
        "Change Management",
        "Process Improvement",
        "Agile",
        "Scrum",
        "Kanban",
        "Waterfall",
        "Jira",
        "Confluence",
        "Azure DevOps",
        "Microsoft Project",
        "Smartsheet"

    ],

    # ==========================================
    # MANUFACTURING AND ENGINEERING
    # ==========================================

    "manufacturing_engineering": [

        "Manufacturing Engineering",
        "Mechanical Engineering",
        "Aerospace Engineering Experience",
        "Automotive Engineering Experience",
        "Supply Chain Risk Management",
        "Production Risk Analysis",
        "Supplier Management",
        "Product Design",
        "Engineering Validation",
        "Quality Management",
        "Manufacturing Process Improvement"

    ],

    # ==========================================
    # SOFTWARE DEVELOPMENT TOOLS
    # ==========================================

    "development_tools": [

        "Python",
        "GitHub",
        "REST APIs",
        "Docker",
        "Render",
        "Lovable",
        "Dify",
        "Onyx",
        "Jupyter Notebook"

    ],

    # ==========================================
    # EDUCATION
    # ==========================================

    "education": [

        "Master of Science in Project Management",

        "Master of Science in Technology Management "
        "with Cloud Computing focus",

        "MicroMasters studies in Computer Science "
        "with Cloud and Cybersecurity focus",

        "Bachelor of Science in Manufacturing Engineering",

        "Bachelor of Science in Mechanical Engineering"

    ],

    # ==========================================
    # CERTIFICATIONS AND TRAINING
    # ==========================================

    "certifications_and_training": [

        "University of Washington AI Product Management",

        "Microsoft AI Product Management",

        "Microsoft Cybersecurity Analyst",

        "Google Project Management",

        "Google Cybersecurity",

        "Microsoft Azure Fundamentals",

        "Cybersecurity Specialist",

        "Digital Forensics Specialist",

        "Scrum Master",

        "Atlassian Administration",

        "AWS Cloud and Security Training"

    ],

    # ==========================================
    # AI PRODUCT PORTFOLIO
    # ==========================================

    "portfolio_projects": [

        {
            "project_name": (
                "AI Manufacturing Shortage "
                "and Production Risk Agent"
            ),

            "role": "Product Owner",

            "skills": [
                "AI Product Management",
                "Machine Learning",
                "Predictive Analytics",
                "Supply Chain Risk",
                "Responsible AI",
                "API Integration"
            ],

            "status": "Prototype Development"
        },

        {
            "project_name": (
                "AI Career Opportunity Agent"
            ),

            "role": "Product Owner",

            "skills": [
                "Agentic AI",
                "Multi-Agent Architecture",
                "Job Matching",
                "Salary Intelligence",
                "Responsible AI",
                "Python"
            ],

            "status": "In Development"
        },

        {
            "project_name": (
                "AI Transformation Initiative"
            ),

            "role": "AI Transformation Program Manager",

            "skills": [
                "Retrieval Augmented Generation",
                "AI Governance",
                "Knowledge Management",
                "AI Testing",
                "Production Readiness"
            ],

            "status": "In Development"
        }

    ]

}


# ==============================================
# CANDIDATE PROFILE AGENT
# ==============================================

class CandidateProfileAgent:

    def __init__(self):

        self.version = "1.0"

        self.profile = deepcopy(
            CANDIDATE_PROFILE
        )

    # ==========================================
    # LOAD PRIVATE PROFILE
    # ==========================================

    def load_private_profile(self):

        profile_path = os.getenv(
            "CANDIDATE_PROFILE_PATH"
        )

        if not profile_path:

            return False

        with open(
            profile_path,
            "r",
            encoding="utf-8"
        ) as file:

            private_profile = json.load(file)

        if not isinstance(private_profile, dict):

            raise ValueError(
                "Candidate profile must be a JSON object."
            )

        self.profile = private_profile

        return True

    # ==========================================
    # GET COMPLETE PROFILE
    # ==========================================

    def get_profile(self):

        return deepcopy(self.profile)

    # ==========================================
    # EXTRACT PROFESSIONAL SKILLS
    # ==========================================

    def get_all_skills(self):

        categories = [

            "ai_product_management",
            "artificial_intelligence",
            "machine_learning",
            "cybersecurity",
            "cloud_computing",
            "responsible_ai",
            "program_management",
            "manufacturing_engineering",
            "development_tools"

        ]

        skills = {}

        for category in categories:

            for skill in self.profile.get(
                category, []
            ):

                if isinstance(skill, str):

                    skills[skill.casefold()] = skill

        return sorted(
            skills.values(),
            key=str.casefold
        )

    # ==========================================
    # GET CAREER PREFERENCES
    # ==========================================

    def get_career_preferences(self):

        return deepcopy(
            self.profile.get(
                "career_preferences", {}
            )
        )

    # ==========================================
    # GET TARGET POSITIONS
    # ==========================================

    def get_target_positions(self):

        return list(
            self.profile.get(
                "target_positions", []
            )
        )

    # ==========================================
    # GET JOB MATCHING PROFILE
    # ==========================================

    def get_matching_profile(self):

        return {

            "skills": self.get_all_skills(),

            "education": deepcopy(
                self.profile.get("education", [])
            ),

            "certifications": deepcopy(
                self.profile.get(
                    "certifications_and_training", []
                )
            ),

            "target_positions": (
                self.get_target_positions()
            ),

            "career_preferences": (
                self.get_career_preferences()
            )

        }

    # ==========================================
    # GENERATE PROFILE SUMMARY
    # ==========================================

    def generate_profile_summary(self):

        return {

            "profile_id": self.profile.get(
                "profile_id"
            ),

            "total_unique_skills": len(
                self.get_all_skills()
            ),

            "target_positions": len(
                self.get_target_positions()
            ),

            "education_entries": len(
                self.profile.get("education", [])
            ),

            "certification_and_training_entries": len(
                self.profile.get(
                    "certifications_and_training", []
                )
            ),

            "portfolio_projects": len(
                self.profile.get(
                    "portfolio_projects", []
                )
            ),

            "career_preferences": (
                self.get_career_preferences()
            )

        }


# ==============================================
# PUBLIC DEMONSTRATION
# ==============================================

if __name__ == "__main__":

    agent = CandidateProfileAgent()

    print("=" * 60)

    print("AI CAREER OPPORTUNITY AGENT")

    print("Candidate Skills Profile")

    print("=" * 60)

    print("\nCandidate Profile Summary:")

    print(json.dumps(
        agent.generate_profile_summary(),
        indent=4
    ))

    print("\nProfessional Skills:")

    print(json.dumps(
        agent.get_all_skills(),
        indent=4
    ))
