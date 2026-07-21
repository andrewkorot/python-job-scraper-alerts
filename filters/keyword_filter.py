def filter_jobs(jobs, keywords):
    matching_jobs = []

    for job in jobs:
        title = job["title"].lower()

        if any(keyword.lower() in title for keyword in keywords):
            matching_jobs.append(job)

    return matching_jobs