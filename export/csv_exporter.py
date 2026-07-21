import csv


def export_to_csv(jobs, filename="data/jobs.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Title",
            "Company",
            "Location",
            "Job URL",
            "Source"
        ])

        for job in jobs:
            writer.writerow([
                job["title"],
                job["company"],
                job["location"],
                job["job_url"],
                job["source"]
            ])

    print(f"Exported {len(jobs)} jobs to CSV")