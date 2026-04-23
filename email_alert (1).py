import smtplib
from email.mime.text import MIMEText

SENDER_EMAIL = "rishasr21@gmail.com"
APP_PASSWORD = "iphpfitivytdpspc"
RECEIVER_EMAIL = "nimisharadhakrishnan9487@gmail.com"


def send_email_alert(job):

    subject = "New Job Alert"

    message = f"""
New Job Found

Role: {job['title']}
Company: {job['company']}
Location: {job['location']}

Match Score: {job['score']}%

Apply here:
{job['link']}
"""

    msg = MIMEText(message)

    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)

    server.send_message(msg)

    server.quit()

    print("Email alert sent successfully!")