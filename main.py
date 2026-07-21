import logging

from scheduler.job_scheduler import start_scheduler
from scraper.sites.remoteok_scraper import scrape_remoteok
from export.csv_exporter import export_to_csv
from database.db_manager import create_table, insert_job
from filters.keyword_filter import filter_jobs


logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_job_scraper():
    logging.info("Scraper started")

    # Create database table if needed
    create_table()

    # Fetch latest jobs
    jobs = scrape_remoteok()

    keywords = [
        "assistant",
        "sales",
        "chrome"
    ]

    # Filter relevant jobs
    filtered_jobs = filter_jobs(jobs, keywords)

    saved_count = 0

    # Save filtered jobs to database
    for job in filtered_jobs:
        if insert_job(
            title=job["title"],
            company=job["company"],
            location=job["location"],
            job_url=job["job_url"],
            source=job["source"]
        ):
            saved_count += 1

    # Export filtered jobs
    export_to_csv(filtered_jobs)

    logging.info(
        f"Found {len(filtered_jobs)} matching jobs, "
        f"saved {saved_count} new jobs"
    )

    print(
        f"Found {len(filtered_jobs)} matching jobs | "
        f"Saved {saved_count} new jobs"
    )


# Start automated scheduler
start_scheduler(run_job_scraper)
