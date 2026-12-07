"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Search Configuration
Version: 1.0
"""

# ==========================================
# SALARY CONFIGURATION
# ==========================================

MIN_ANNUAL_SALARY = 100000
SALARY_CURRENCY = "USD"
COMPENSATION_TYPE = "base_salary"

ENABLE_SALARY_ALERTS = True
INCLUDE_POTENTIAL_SALARY_MATCHES = True

# ==========================================
# REMOTE EMPLOYMENT CONFIGURATION
# ==========================================

REMOTE_ONLY = True
TARGET_COUNTRY = "United States"

PREFERRED_TIME_ZONES = [
    "Pacific",
    "Eastern"
]

# ==========================================
# TARGET JOB TITLES
# ==========================================

TARGET_JOB_TITLES = [ # ==========================================
# TARGET JOB TITLES
# ==========================================

TARGET_JOB_TITLES = [

    # AI Product Management
    "AI Product Manager",
    "Senior AI Product Manager",
    "Principal AI Product Manager",
    "Associate AI Product Manager",
    "Artificial Intelligence Product Manager",
    "Machine Learning Product Manager",
    "ML Product Manager",
    "Generative AI Product Manager",
    "Agentic AI Product Manager",
    "Technical AI Product Manager",
    "Product Manager AI",
    "Product Manager AI ML",
    "Product Manager Artificial Intelligence",
    "Product Manager Machine Learning",
    "Product Manager Generative AI",
    "AI Platform Product Manager",
    "AI Solutions Product Manager",

    # AI Project and Program Management
    "AI Program Manager",
    "AI Project Manager",
    "AI Technical Program Manager",
    "AI Transformation Program Manager",
    "AI Transformation Manager",
    "Machine Learning Program Manager",
    "AI Implementation Manager",
    "AI Delivery Manager",
    "AI Program Lead",

    # Technical Product and Program Management
    "Technical Product Manager",
    "Senior Technical Product Manager",
    "Technical Program Manager",
    "Senior Technical Program Manager",
    "Technical Project Manager",
    "Senior Technical Project Manager",
    "Technology Program Manager",
    "Technology Project Manager",
    "Digital Transformation Program Manager",

    # Cybersecurity and Cloud Security
    "Cybersecurity Project Manager",
    "Senior Cybersecurity Project Manager",
    "Cybersecurity Program Manager",
    "Cyber Security Project Manager",
    "Cyber Security Program Manager",
    "Security Project Manager",
    "Security Program Manager",
    "Security Technical Program Manager",
    "Information Security Project Manager",
    "Information Security Program Manager",
    "Cloud Security Project Manager",
    "Cloud Security Program Manager",
    "Security Operations Program Manager",
    "AI Security Project Manager",
    "AI Security Program Manager",
    "Product Security Program Manager",

    # AI Governance and Responsible AI
    "AI Governance Program Manager",
    "AI Governance Manager",
    "Responsible AI Program Manager",
    "Responsible AI Manager",
    "AI Risk Manager",
    "AI Compliance Manager",
    "AI Safety Program Manager",

    # Manufacturing and Supply Chain
    "Manufacturing Technology Program Manager",
    "Supply Chain Technology Product Manager",
    "Supply Chain Product Manager",
    "Manufacturing Product Manager",
    "Supply Chain Program Manager",

    # Leadership
    "Director of AI Transformation",
    "Director of AI Product Management",
    "Director of Technical Program Management",
    "Director of Cybersecurity",
    "Director of AI Governance",
    "Director of Responsible AI",
    "Head of AI Product",
    "Head of AI Governance"
]
   ]

# ==========================================
# TARGET PROFESSIONAL SKILLS
# ==========================================

TARGET_SKILLS = [
    "Artificial Intelligence",
    "Machine Learning",
    "Agentic AI",
    "Generative AI",
    "AI Product Management",
    "AI Governance",
    "Responsible AI",
    "Product Strategy",
    "Product Roadmap",
    "Technical Program Management",
    "Project Management",
    "Cybersecurity",
    "Cloud Security",
    "Azure",
    "AWS",
    "Python",
    "REST APIs",
    "Risk Management",
    "Data Analytics",
    "Agile",
    "Scrum",
    "Stakeholder Management",
    "Digital Transformation",
    "Manufacturing",
    "Supply Chain",
    "Healthcare Technology"
]

# ==========================================
# EXPERIENCE LEVEL
# ==========================================

TARGET_EXPERIENCE_LEVELS = [
    "Mid-Level",
    "Senior",
    "Lead",
    "Principal",
    "Manager",
    "Director",
    "Vice President",
    "Executive"
]

# ==========================================
# EMPLOYMENT TYPE
# ==========================================

EMPLOYMENT_TYPES = [
    "Full-Time",
    "Contract",
    "Part-Time",
    "Fractional",
    "Consulting"
]

# ==========================================
# JOB MATCHING CONFIGURATION
# ==========================================

MIN_MATCH_SCORE = 85

MATCHING_WEIGHTS = {
    "technical_skills": 30,
    "professional_experience": 25,
    "leadership_experience": 20,
    "industry_knowledge": 10,
    "education_certifications": 10,
    "transferable_skills": 5
}

# ==========================================
# SEARCH AND NOTIFICATION CONFIGURATION
# ==========================================

SEARCH_FREQUENCY = "daily"

ENABLE_DAILY_JOB_REPORT = True
ENABLE_REMOTE_JOB_ALERTS = True
ENABLE_DUPLICATE_DETECTION = True
ENABLE_APPLICATION_STATUS_ALERTS = True

# ==========================================
# RESPONSIBLE AI GOVERNANCE
# ==========================================

ENABLE_AUTO_APPLICATION = False
REQUIRE_HUMAN_APPROVAL = True
REQUIRE_RESUME_VALIDATION = True
REQUIRE_SOURCE_VERIFICATION = True
ENABLE_AUDIT_LOGGING = True

ALLOW_FABRICATED_QUALIFICATIONS = False
ALLOW_DUPLICATE_APPLICATIONS = False
ALLOW_UNAUTHORIZED_SUBMISSIONS = False

# ==========================================
# DEVELOPMENT ENVIRONMENT
# ==========================================

ENVIRONMENT = "development"
USE_SYNTHETIC_DATA = True
DEBUG_MODE = True
