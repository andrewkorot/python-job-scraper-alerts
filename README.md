# Job Scraper Alerts

This project started as a way to automate the process of finding remote jobs and storing them for later review.

Instead of manually checking job boards every day, the application fetches remote job listings, stores them in a local SQLite database, exports them to CSV, and can send notifications automatically.

## Features

* Scrapes remote jobs from RemoteOK
* Stores job listings in SQLite
* Prevents duplicate entries
* Filters jobs using keywords
* Exports results to CSV
* Supports email notifications
* Runs automatically using a scheduler
* Generates logs for monitoring

## Why I Built This

I wanted to practice working with APIs, databases, automation, file handling, and Python project structure while building something that solves a real-world problem.

This project helped me learn:

* API integration
* Data processing
* SQLite databases
* Python automation
* Scheduling tasks
* Logging and debugging
* Organizing larger Python projects

## Tech Stack

* Python
* SQLite
* Requests
* BeautifulSoup4
* Schedule
* CSV
* Logging

## Running the Project

```bash
pip install -r requirements.txt
python main.py
```

## Future Improvements

* Add more job sources
* Build a FastAPI backend
* Create a web dashboard
* Add Telegram notifications
* Improve job filtering

## Author

PRANAV TYAGI
