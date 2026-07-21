import sqlite3

DB_NAME = "jobs.db"


def get_connection():
    """Create and return a database connection."""
    return sqlite3.connect(DB_NAME)


def create_table():
    """Create the jobs table if it doesn't already exist."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            location TEXT,
            job_url TEXT UNIQUE,
            source TEXT,
            scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def insert_job(title, company, location, job_url, source):
    """Store a new job listing in the database."""

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO jobs (
                title,
                company,
                location,
                job_url,
                source
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            title,
            company,
            location,
            job_url,
            source
        ))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        # Skip duplicate jobs based on unique URL
        return False

    finally:
        conn.close()


def get_all_jobs():
    """Fetch all saved jobs from the database."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM jobs
        ORDER BY scraped_at DESC
    """)

    jobs = cursor.fetchall()

    conn.close()

    return jobs


def get_job_count():
    """Return the total number of jobs stored."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM jobs")

    count = cursor.fetchone()[0]

    conn.close()

    return count