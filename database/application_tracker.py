"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Application Tracking Database
Version: 1.0

Purpose:
Store job opportunities, salary intelligence,
candidate matching scores, application status,
human approvals, and audit history.
"""

import sqlite3
import os

from pathlib import Path
from contextlib import closing
from datetime import datetime, timezone


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DATABASE_PATH = Path(
    os.getenv(
        "CAREER_DATABASE_PATH",
        str(
            Path.home()
            / ".obtainable_ai"
            / "career_applications.db"
        )
    )
)


def current_timestamp():

    return datetime.now(
        timezone.utc
    ).isoformat()


# ==========================================
# APPLICATION TRACKING DATABASE
# ==========================================

class ApplicationTracker:

    def __init__(self, database_path=None):

        self.database_path = Path(
            database_path or DATABASE_PATH
        )

        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.initialize_database()

    # ======================================
    # DATABASE CONNECTION
    # ======================================

    def connect(self):

        connection = sqlite3.connect(
            self.database_path
        )

        connection.row_factory = sqlite3.Row

        connection.execute(
            "PRAGMA foreign_keys = ON"
        )

        return connection

    # ======================================
    # INITIALIZE DATABASE
    # ======================================

    def initialize_database(self):

        with closing(self.connect()) as conn:

            with conn:

                conn.executescript("""

                CREATE TABLE IF NOT EXISTS jobs (

                    job_id INTEGER PRIMARY KEY
                        AUTOINCREMENT,

                    company TEXT NOT NULL,

                    job_title TEXT NOT NULL,

                    job_url TEXT NOT NULL UNIQUE,

                    location TEXT,

                    remote_status TEXT,

                    salary_min REAL,

                    salary_max REAL,

                    currency TEXT DEFAULT 'USD',

                    match_score REAL CHECK (
                        match_score BETWEEN 0 AND 100
                    ),

                    application_status TEXT
                        DEFAULT 'Discovered',

                    approval_status TEXT
                        DEFAULT 'Pending',

                    approved_at TEXT,

                    application_date TEXT,

                    recruiter_response TEXT,

                    interview_date TEXT,

                    follow_up_date TEXT,

                    notes TEXT,

                    created_at TEXT NOT NULL,

                    updated_at TEXT NOT NULL

                );


                CREATE TABLE IF NOT EXISTS audit_log (

                    audit_id INTEGER PRIMARY KEY
                        AUTOINCREMENT,

                    job_id INTEGER NOT NULL,

                    action TEXT NOT NULL,

                    previous_value TEXT,

                    new_value TEXT,

                    timestamp TEXT NOT NULL,

                    FOREIGN KEY (job_id)
                        REFERENCES jobs(job_id)

                );

                """)

    # ======================================
    # ADD JOB OPPORTUNITY
    # ======================================

    def add_job(self, job):

        salary_min = job.get("salary_min")
        salary_max = job.get("salary_max")

        if salary_min is not None and salary_min < 0:

            raise ValueError(
                "Minimum salary cannot be negative."
            )

        if salary_max is not None and salary_max < 0:

            raise ValueError(
                "Maximum salary cannot be negative."
            )

        if (
            salary_min is not None
            and salary_max is not None
            and salary_min > salary_max
        ):

            raise ValueError(
                "Invalid salary range."
            )

        timestamp = current_timestamp()

        with closing(self.connect()) as conn:

            with conn:

                cursor = conn.execute("""

                    INSERT INTO jobs (

                        company,
                        job_title,
                        job_url,
                        location,
                        remote_status,
                        salary_min,
                        salary_max,
                        currency,
                        match_score,
                        created_at,
                        updated_at

                    )

                    VALUES (
                        ?, ?, ?, ?, ?, ?,
                        ?, ?, ?, ?, ?
                    )

                    ON CONFLICT(job_url)
                    DO NOTHING

                """, (

                    job["company"],
                    job["job_title"],
                    job["job_url"],
                    job.get("location"),
                    job.get("remote_status"),
                    salary_min,
                    salary_max,
                    job.get("currency", "USD"),
                    job.get("match_score"),
                    timestamp,
                    timestamp

                ))

                if cursor.rowcount == 0:

                    existing = conn.execute(

                        """
                        SELECT job_id
                        FROM jobs
                        WHERE job_url = ?
                        """,

                        (job["job_url"],)

                    ).fetchone()

                    return existing["job_id"]

                job_id = cursor.lastrowid

                self.log_action(

                    conn,
                    job_id,
                    "JOB_DISCOVERED",
                    None,
                    "Discovered"

                )

                return job_id

    # ======================================
    # HUMAN APPROVAL
    # ======================================

    def approve_application(self, job_id):

        with closing(self.connect()) as conn:

            with conn:

                cursor = conn.execute("""

                    UPDATE jobs

                    SET approval_status = 'Approved',
                        application_status = 'Approved',
                        approved_at = ?,
                        updated_at = ?

                    WHERE job_id = ?

                    AND application_status =
                        'Pending Approval'

                    AND approval_status = 'Pending'

                """, (

                    current_timestamp(),
                    current_timestamp(),
                    job_id

                ))

                if cursor.rowcount != 1:

                    raise ValueError(
                        "Job is not pending approval."
                    )

                self.log_action(

                    conn,
                    job_id,
                    "HUMAN_APPROVAL",
                    "Pending",
                    "Approved"

                )

    # ======================================
    # UPDATE APPLICATION STATUS
    # ======================================

    def update_status(
        self,
        job_id,
        new_status,
        submission_confirmed=False
    ):

        allowed_transitions = {

            "Discovered": [
                "Qualified",
                "Closed"
            ],

            "Qualified": [
                "Pending Approval",
                "Closed"
            ],

            "Pending Approval": [
                "Withdrawn",
                "Closed"
            ],

            "Approved": [
                "Submitted",
                "Withdrawn",
                "Closed"
            ],

            "Submitted": [
                "Recruiter Response",
                "Interview",
                "Rejected",
                "Withdrawn",
                "Closed"
            ],

            "Recruiter Response": [
                "Interview",
                "Offer",
                "Rejected",
                "Withdrawn",
                "Closed"
            ],

            "Interview": [
                "Offer",
                "Rejected",
                "Withdrawn",
                "Closed"
            ],

            "Offer": [
                "Closed",
                "Withdrawn"
            ]

        }

        with closing(self.connect()) as conn:

            with conn:

                job = conn.execute(

                    """
                    SELECT *
                    FROM jobs
                    WHERE job_id = ?
                    """,

                    (job_id,)

                ).fetchone()

                if job is None:

                    raise ValueError("Job not found.")

                old_status = job["application_status"]

                if new_status not in (
                    allowed_transitions.get(
                        old_status, []
                    )
                ):

                    raise ValueError(
                        "Invalid status transition."
                    )

                if new_status == "Submitted":

                    if job["approval_status"] != "Approved":

                        raise PermissionError(
                            "Human approval required."
                        )

                    if not submission_confirmed:

                        raise ValueError(
                            "Submission confirmation required."
                        )

                application_date = (
                    current_timestamp()
                    if new_status == "Submitted"
                    else job["application_date"]
                )

                conn.execute("""

                    UPDATE jobs

                    SET application_status = ?,
                        application_date = ?,
                        updated_at = ?

                    WHERE job_id = ?

                """, (

                    new_status,
                    application_date,
                    current_timestamp(),
                    job_id

                ))

                self.log_action(

                    conn,
                    job_id,
                    "STATUS_UPDATED",
                    old_status,
                    new_status

                )

    # ======================================
    # RECORD FOLLOW-UP ACTIVITIES
    # ======================================

    def record_follow_up(
        self,
        job_id,
        recruiter_response=None,
        interview_date=None,
        follow_up_date=None
    ):

        with closing(self.connect()) as conn:

            with conn:

                cursor = conn.execute("""

                    UPDATE jobs

                    SET recruiter_response =
                        COALESCE(?, recruiter_response),

                        interview_date =
                        COALESCE(?, interview_date),

                        follow_up_date =
                        COALESCE(?, follow_up_date),

                        updated_at = ?

                    WHERE job_id = ?

                """, (

                    recruiter_response,
                    interview_date,
                    follow_up_date,
                    current_timestamp(),
                    job_id

                ))

                if cursor.rowcount != 1:

                    raise ValueError("Job not found.")

                self.log_action(

                    conn,
                    job_id,
                    "FOLLOW_UP_UPDATED",
                    None,
                    "Activity recorded"

                )

    # ======================================
    # RETRIEVE JOB OPPORTUNITIES
    # ======================================

    def get_jobs(self):

        with closing(self.connect()) as conn:

            rows = conn.execute("""

                SELECT *
                FROM jobs

                ORDER BY
                    match_score DESC,
                    created_at DESC

            """).fetchall()

            return [dict(row) for row in rows]

    # ======================================
    # HIGH-VALUE CAREER OPPORTUNITIES
    # ======================================

    def get_high_value_jobs(
        self,
        minimum_salary,
        minimum_match_score=85
    ):

        with closing(self.connect()) as conn:

            rows = conn.execute("""

                SELECT *
                FROM jobs

                WHERE salary_min >= ?

                AND match_score >= ?

                AND currency = 'USD'

                AND application_status NOT IN (
                    'Rejected',
                    'Withdrawn',
                    'Closed'
                )

                ORDER BY
                    match_score DESC,
                    salary_min DESC

            """, (

                minimum_salary,
                minimum_match_score

            )).fetchall()

            return [dict(row) for row in rows]

    # ======================================
    # APPLICATION PERFORMANCE SUMMARY
    # ======================================

    def get_summary(self):

        with closing(self.connect()) as conn:

            total = conn.execute(

                "SELECT COUNT(*) FROM jobs"

            ).fetchone()[0]

            statuses = conn.execute("""

                SELECT application_status,
                       COUNT(*) AS total

                FROM jobs

                GROUP BY application_status

            """).fetchall()

            submitted = conn.execute("""

                SELECT COUNT(*)
                FROM jobs

                WHERE application_date IS NOT NULL

            """).fetchone()[0]

            return {

                "total_opportunities": total,

                "total_submitted": submitted,

                "status_summary": {

                    row["application_status"]:
                    row["total"]

                    for row in statuses

                }

            }

    # ======================================
    # RESPONSIBLE AI AUDIT TRAIL
    # ======================================

    def log_action(
        self,
        connection,
        job_id,
        action,
        previous_value,
        new_value
    ):

        connection.execute("""

            INSERT INTO audit_log (

                job_id,
                action,
                previous_value,
                new_value,
                timestamp

            )

            VALUES (?, ?, ?, ?, ?)

        """, (

            job_id,
            action,
            previous_value,
            new_value,
            current_timestamp()

        ))

    def get_audit_history(self, job_id):

        with closing(self.connect()) as conn:

            rows = conn.execute("""

                SELECT *
                FROM audit_log

                WHERE job_id = ?

                ORDER BY audit_id

            """, (job_id,)).fetchall()

            return [dict(row) for row in rows]


# ==========================================
# SYNTHETIC DEMONSTRATION
# ==========================================

if __name__ == "__main__":

    import json
    import tempfile

    with tempfile.TemporaryDirectory() as folder:

        tracker = ApplicationTracker(

            Path(folder) / "demo.db"

        )

        sample_job = {

            "company": "Example AI Corporation",

            "job_title": "Senior AI Product Manager",

            "job_url": "https://example.com/jobs/001",

            "location": "United States",

            "remote_status": "Remote",

            "salary_min": 225000,

            "salary_max": 275000,

            "currency": "USD",

            "match_score": 96

        }

        job_id = tracker.add_job(sample_job)

        tracker.update_status(
            job_id,
            "Qualified"
        )

        tracker.update_status(
            job_id,
            "Pending Approval"
        )

        print("APPLICATION TRACKING SUMMARY")

        print(json.dumps(
            tracker.get_summary(),
            indent=4
        ))

        print("\nHIGH-VALUE OPPORTUNITIES")

        print(json.dumps(
            tracker.get_high_value_jobs(200000),
            indent=4
        ))

        print("\nAUDIT HISTORY")

        print(json.dumps(
            tracker.get_audit_history(job_id),
            indent=4
        ))
