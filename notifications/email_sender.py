import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def send_email(sender_email, sender_password, receiver_email, jobs):
    subject = "Job Scraper Alert"

    body = ""

    for job in jobs:
        body += (
            f"Title: {job['title']}\n"
            f"Company: {job['company']}\n"
            f"Location: {job['location']}\n"
            f"URL: {job['job_url']}\n"
            f"{'-'*50}\n"
        )

    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = subject

    message.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()

        server.login(sender_email, sender_password)

        server.send_message(message)

        server.quit()

        print("Email sent successfully!")

    except Exception as e:
        print("Email Error:", e)