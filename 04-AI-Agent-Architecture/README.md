# 04 — AI Agent Architecture

## AI Career Opportunity Agent

An Obtainable AI™ Product Initiative

**Product Owner:** Rena Cummings

**Architecture Version:** 1.0

**Status:** Proposed Architecture — Pending Implementation

## 1. Architecture Objective

Design a modular, secure, scalable, and governed
multi-agent AI architecture supporting intelligent
job discovery, salary intelligence, candidate matching,
resume personalization, automated application submission,
and career opportunity tracking.

## 2. Architecture Design Principles

- Modular agent-based architecture
- API-driven integration
- Separation of responsibilities
- Secure data management
- Explainable AI decision-making
- Human-in-the-loop governance
- Configurable automation
- Scalability and maintainability
- Auditability and traceability
- Privacy and security by design

## 3. Architecture Layers

| Layer | Responsibility |
|---|---|
| Data Source Layer | Authorized employment sources |
| Orchestration Layer | Agent coordination and scheduling |
| Intelligence Layer | AI matching and salary analysis |
| Decision Layer | Opportunity qualification |
| Automation Layer | Resume generation and application workflows |
| Governance Layer | Security, validation, and authorization |
| Persistence Layer | Secure database and audit records |
| Notification Layer | Job alerts and application updates |

## 4. AI Agent Components

| Agent ID | Agent | Primary Responsibility |
|---|---|---|
| AG-001 | Orchestrator | Coordinate workflows |
| AG-002 | Job Discovery | Discover employment opportunities |
| AG-003 | Salary Intelligence | Evaluate compensation |
| AG-004 | Remote Employment | Verify remote eligibility |
| AG-005 | Job Matching | Evaluate candidate qualifications |
| AG-006 | Resume Tailoring | Personalize resumes |
| AG-007 | Application | Submit authorized applications |
| AG-008 | Application Tracking | Monitor application outcomes |
| AG-009 | Notification | Deliver alerts and updates |
| AG-010 | Responsible AI Governance | Enforce governance controls |

## 5. System Architecture Diagram

```mermaid
flowchart TD
    A[Daily Scheduled Workflow] --> B[AI Orchestrator]
    B --> C[Job Discovery Agent]
    C --> D[Salary Intelligence Agent]
    C --> E[Remote Employment Agent]
    C --> F[Job Matching Agent]

    P[Private Candidate Profile] --> F

    D --> G[Opportunity Qualification Engine]
    E --> G
    F --> G

    G --> H[Notification Agent]
    G --> I[Resume Tailoring Agent]
    P --> I

    I --> J[Governance and Authorization]
    J --> K{Authorized?}

    K -->|Yes| L[Application Agent]
    K -->|Review Required| M[Human Review]
    M --> J

    L --> N[Application Tracking Agent]
    N --> H

    C --> O[(Secure Database)]
    J --> O
    L --> O
    N --> O
```

## 6. Proposed Technology Architecture

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend API | FastAPI |
| AI Models | OpenAI / Azure OpenAI |
| AI Orchestration | Python initially |
| Advanced AI Orchestration | Microsoft AI Foundry - Future |
| Workflow Automation | n8n |
| Natural Language Processing | Embeddings and semantic matching |
| Machine Learning | scikit-learn where appropriate |
| Database | PostgreSQL |
| Application Automation | Playwright where permitted |
| Hosting | Render |
| Source Control | GitHub |
| Testing | Pytest |
| Notifications | Email and supported APIs |
| Dashboard | Future implementation |

## 7. Job Discovery Data Sources

Potential sources for technical evaluation:

- Employer career websites
- Greenhouse public job board APIs
- Lever public job posting APIs
- Authorized job search APIs
- Approved employment platform integrations

All integrations require access and policy review.

## 8. Candidate Profile Architecture

The private candidate profile will contain:

- Professional experience
- Technical skills
- Leadership competencies
- Education
- Certifications
- Industry experience
- Verified professional accomplishments
- Career preferences
- Compensation preferences
- Remote employment preferences
- Application authorization settings

Actual candidate information must remain outside
the public GitHub repository.

## 9. AI Job Matching Architecture

The proposed matching engine will combine:

- Job description analysis
- Keyword extraction
- Semantic similarity
- Transferable skills analysis
- Mandatory qualification verification
- Leadership competency matching
- Experience level evaluation
- Explainable scoring

### Proposed Matching Weights

| Matching Dimension | Weight |
|---|---:|
| Technical Skills | 30% |
| Professional Experience | 25% |
| Leadership Experience | 20% |
| Industry and Domain Knowledge | 10% |
| Education and Certifications | 10% |
| Transferable Skills | 5% |
| Total | 100% |

Initial match threshold: 85%.

Weights and thresholds require validation.

Mandatory qualification gaps must be evaluated
separately from the overall match score.

## 10. Salary Intelligence Architecture

The Salary Intelligence Agent will evaluate:

- Published minimum salary
- Published maximum salary
- Compensation currency
- Base salary
- Total compensation
- Hourly contract rates
- Compensation source
- Geographic compensation restrictions

Initial annual salary threshold: $200,000 USD.

### Salary Classification

- CONFIRMED: Published minimum meets the threshold.
- POTENTIAL: Published range crosses the threshold.
- BELOW_THRESHOLD: Published maximum is below the threshold.
- UNKNOWN: Compensation is missing or unverified.

Salary alerts must distinguish confirmed and
potential compensation opportunities.

## 11. Application Decision Engine

The system will evaluate:

1. Job availability.
2. Candidate role preferences.
3. Remote employment eligibility.
4. Compensation requirements.
5. Candidate qualification alignment.
6. Mandatory qualification gaps.
7. Duplicate application status.
8. Resume factual integrity.
9. Candidate authorization.
10. Employment platform permissions.

### Decision Outcomes

- QUALIFIED
- NOT_QUALIFIED
- REVIEW_REQUIRED
- APPROVED_FOR_SUBMISSION
- SUBMITTED
- SUBMISSION_FAILED

A submission is successful only when confirmation
has been received and recorded.

## 12. Proposed Database Architecture

| Table | Purpose |
|---|---|
| candidate_profiles | Private candidate information |
| candidate_skills | Verified candidate competencies |
| job_postings | Discovered employment opportunities |
| salary_records | Compensation information |
| job_match_results | AI matching results |
| resume_versions | Tailored resume references |
| applications | Application lifecycle records |
| notifications | Alert history |
| approvals | Candidate authorization records |
| audit_logs | Agent decisions and activities |
| agent_execution_logs | Workflow execution records |

## 13. Proposed API Architecture

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /jobs/discover | Discover employment opportunities |
| GET | /jobs | Retrieve discovered jobs |
| POST | /jobs/match | Evaluate candidate alignment |
| POST | /salary/evaluate | Evaluate compensation |
| POST | /resume/tailor | Generate tailored resume |
| POST | /applications/approve | Record authorization |
| POST | /applications/submit | Submit authorized application |
| GET | /applications | Retrieve application records |
| GET | /notifications | Retrieve notification history |
| GET | /audit | Retrieve authorized audit records |
| GET | /health | Monitor system availability |

All sensitive endpoints require authentication
and appropriate authorization.

## 14. Security and Responsible AI Architecture

- Authentication and authorization
- Role-based access control
- Encryption in transit and at rest
- Secure credential management
- Candidate data minimization
- Prompt injection protection
- Untrusted job description isolation
- Factual resume verification
- Human approval for sensitive decisions
- Duplicate application prevention
- Audit logging
- Data retention and deletion controls
- Emergency automation stop capability

AI-generated content must not directly authorize
external actions or override security policies.

## 15. Deployment Architecture

### Public GitHub Repository

- Product documentation
- Source code
- Architecture diagrams
- Synthetic demonstration data
- Test cases
- Governance documentation

### Private Runtime Environment

- Actual candidate resumes
- Personal information
- API credentials
- Application history
- Recruiter communications
- Authorization records
- Private audit records

### Proposed Environments

- Local development
- Staging and testing
- Production

Each environment must maintain separate credentials
and appropriate data isolation.

## 16. Implementation Roadmap

### Phase 1

- Job Discovery Agent
- Salary Intelligence Agent
- Remote Employment Agent
- Notification Agent

### Phase 2

- Candidate Profile
- Job Matching Agent
- Resume Tailoring Agent

### Phase 3

- Responsible AI Governance controls
- Application Agent
- Authorization workflows

### Phase 4

- Application Tracking Agent
- Recruiter response monitoring
- Follow-up notifications

### Phase 5

- Career intelligence analytics
- Advanced agent orchestration
- Optional dashboard

Security and governance controls apply from Phase 1.

## 17. Architecture Validation

- Unit testing
- API integration testing
- Salary classification testing
- Remote eligibility testing
- AI matching evaluation
- Resume factual integrity testing
- Application authorization testing
- Security and privacy testing
- End-to-end workflow testing
- User acceptance testing

All architecture components remain proposed until
implemented and validated.

---

Obtainable AI™

Practical. Secure. Transparent. Governed.
