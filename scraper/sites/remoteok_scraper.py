import requests


def scrape_remoteok():
    # RemoteOK public API endpoint
    url = "https://remoteok.com/api"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        data = response.json()

        jobs = []

        # First element contains metadata, skip it
        for item in data[1:11]:
            jobs.append({
                "title": item.get("position", "N/A"),
                "company": item.get("company", "N/A"),
                "location": item.get("location", "Remote"),
                "job_url": item.get("url", ""),
                "source": "RemoteOK"
            })

        return jobs

    except Exception as e:
        print("Error:", e)
        return []