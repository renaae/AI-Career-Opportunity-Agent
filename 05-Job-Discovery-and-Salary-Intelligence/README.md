# 05 — Job Discovery & Salary Intelligence

## AI Career Opportunity Agent

An Obtainable AI™ Product Initiative

**Product Owner:** Rena Cummings

**Version:** 1.0

**Status:** Phase 1 — Development Initiated

## 1. Development Objective

Develop an automated job discovery and salary intelligence
workflow that identifies relevant employment opportunities,
evaluates remote employment eligibility, analyzes published
compensation, and delivers personalized job notifications.

## 2. Initial Target Positions

- AI Product Manager
- Senior AI Product Manager
- Principal AI Product Manager
- AI Program Manager
- AI Transformation Program Manager
- AI and Machine Learning Product Manager
- Technical Product Manager — AI/ML
- Technical Program Manager
- Cybersecurity Program Manager
- Security Project Manager
- AI Security Program Manager
- Responsible AI Program Manager
- AI Governance Program Manager
- Director of AI Transformation
- Director of Technical Program Management
- Director of Cybersecurity Programs

## 3. Initial Search Configuration

| Parameter | Initial Setting |
|---|---|
| Employment Location | United States |
| Work Arrangement | Fully Remote |
| Annual Salary Threshold | $200,000 USD |
| Compensation Type | Base Salary |
| Experience Level | Mid-Level through Executive |
| Search Frequency | Daily |
| Employment Type | Configurable |
| Salary Notifications | Enabled |
| Duplicate Detection | Enabled |
| Application Automation | Future Phase |

All search parameters will be configurable.

## 4. Phase 1 Agent Components

### Job Discovery Agent

- Retrieve employment opportunities from authorized sources.
- Extract job titles and employer information.
- Capture job descriptions and application URLs.
- Identify posting dates.
- Detect duplicate and expired opportunities.

### Remote Employment Agent

- Classify remote, hybrid, and on-site positions.
- Evaluate United States employment eligibility.
- Identify geographic restrictions.
- Identify time zone requirements.
- Identify travel requirements.
- Flag ambiguous remote classifications.

### Salary Intelligence Agent

- Extract published compensation information.
- Identify minimum and maximum salary.
- Distinguish base salary from total compensation.
- Identify compensation currency.
- Evaluate configurable salary thresholds.
- Flag missing or unverified compensation.

### Notification Agent

- Deliver daily job discovery summaries.
- Trigger high-compensation opportunity alerts.
- Identify newly discovered positions.
- Include source and application links.
- Prevent duplicate notifications.
- Report workflow errors.

## 5. Salary Classification Logic

| Classification | Business Rule |
|---|---|
| CONFIRMED | Published minimum salary is at least $200,000 |
| POTENTIAL | Published salary range includes $200,000 |
| BELOW_THRESHOLD | Published maximum salary is below $200,000 |
| UNKNOWN | Salary is missing, ambiguous, or unverified |

Confirmed and potential opportunities must be
identified separately in notifications.

## 6. Salary Intelligence Test Scenarios

| Test ID | Published Annual Base Salary | Expected Result |
|---|---|---|
| ST-001 | $210,000–$250,000 | CONFIRMED |
| ST-002 | $180,000–$230,000 | POTENTIAL |
| ST-003 | $120,000–$180,000 | BELOW_THRESHOLD |
| ST-004 | Not disclosed | UNKNOWN |
| ST-005 | $200,000–$240,000 | CONFIRMED |
| ST-006 | $190,000–$200,000 | POTENTIAL |

These scenarios use synthetic data.

## 7. Proposed Job Opportunity Data Model

| Field | Description |
|---|---|
| job_id | Unique job identifier |
| job_title | Employment position |
| company | Employer name |
| job_description | Published job requirements |
| location | Employment location |
| remote_status | Remote employment classification |
| geographic_eligibility | Candidate location eligibility |
| salary_min | Published minimum compensation |
| salary_max | Published maximum compensation |
| currency | Compensation currency |
| compensation_type | Base salary or total compensation |
| salary_classification | Salary threshold result |
| employment_type | Full-time, contract, or other |
| posting_date | Published posting date |
| discovered_date | Agent discovery date |
| source | Employment information source |
| application_url | Original application link |
| notification_status | Alert delivery status |

## 8. Proposed Data Sources

- Greenhouse public job board APIs
- Lever public job posting APIs
- Employer career websites
- Authorized employment search APIs
- Approved job platform integrations

Data sources must undergo technical feasibility
and employment platform policy review.

## 9. Python Development Components

| File | Responsibility |
|---|---|
| config.py | Search preferences and configuration |
| job_discovery.py | Retrieve job opportunities |
| salary_intelligence.py | Classify compensation |
| remote_employment.py | Evaluate remote eligibility |
| notification_agent.py | Generate and deliver notifications |
| main.py | Coordinate workflow execution |
| requirements.txt | Manage Python dependencies |

## 10. Proposed Notification Format

HIGH-COMPENSATION CAREER OPPORTUNITY

Position: Senior AI Product Manager
Company: Example Technology Company
Location: United States — Fully Remote
Published Base Salary: $210,000–$250,000
Salary Classification: CONFIRMED
Employment Type: Full-Time
Source: Employer Career Website
Application Link: Synthetic demonstration link

Recommended Action: Review opportunity.

This notification is a synthetic demonstration,
not an actual employment opportunity.

## 11. Responsible AI and Security Controls

- Use authorized employment data sources.
- Preserve original job posting information.
- Distinguish verified and estimated compensation.
- Treat job descriptions as untrusted external data.
- Protect candidate information.
- Store API credentials securely.
- Prevent duplicate notifications.
- Maintain workflow execution logs.
- Avoid discriminatory matching criteria.
- Do not submit applications during Phase 1.

## 12. Phase 1 Acceptance Criteria

- Retrieve jobs from at least one authorized source.
- Identify relevant target positions.
- Correctly classify remote employment status.
- Evaluate published annual compensation.
- Pass salary classification test scenarios.
- Identify missing salary information.
- Generate high-compensation job notifications.
- Prevent duplicate alerts.
- Record workflow errors.
- Protect credentials and private candidate information.

## 13. Development Tracker

| Component | Status |
|---|---|
| Phase 1 Requirements | Drafted |
| Search Configuration | Not Started |
| Job Discovery Agent | Not Started |
| Salary Intelligence Agent | Not Started |
| Remote Employment Agent | Not Started |
| Notification Agent | Not Started |
| Database Integration | Not Started |
| Automated Scheduling | Not Started |
| Unit Testing | Not Started |
| Integration Testing | Not Started |
| Deployment | Not Started |

---

Obtainable AI™

Practical. Secure. Transparent. Governed.
