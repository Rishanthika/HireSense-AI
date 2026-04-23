import schedule
import time

from agents.job_monitor_agent import monitor_jobs
from agents.email_alert import send_email_alert

def start_job_monitor(role, skills):

    print("Job monitoring started...")

    def check_jobs():

        print("Checking new jobs...")

        alerts = monitor_jobs(role, skills)

        for alert in alerts:
            send_email_alert(alert)

    schedule.every(2).minutes.do(check_jobs)

    while True:
        schedule.run_pending()
        time.sleep(60)