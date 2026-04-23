import requests
from email_alert import send_email_alert

def fetch_jobs(role):

    url = "https://remotive.com/api/remote-jobs"

    response = requests.get(url)
    data = response.json()

    jobs = data["jobs"]

    filtered_jobs = []

    for job in jobs:

        title = job["title"].lower()

        if role.lower() in title:

            job_info = {
                "title": job["title"],
                "company": job["company_name"],
                "location": job["candidate_required_location"],
                "url": job["url"],
                "description": job["description"]
            }

            filtered_jobs.append(job_info)

    return filtered_jobs


def calculate_match_score(job_description, skills):

    score = 0

    description = job_description.lower()

    for skill in skills:

        if skill in description:
            score += 1

    if len(skills) == 0:
        return 0

    return int((score / len(skills)) * 100)


def monitor_jobs(role, skills):

    jobs = fetch_jobs(role)

    alerts = []

    for job in jobs[:5]:

        score = calculate_match_score(job["description"], skills)

        alert = f"""
New Job Found

Role: {job['title']}
Company: {job['company']}
Location: {job['location']}

Match Score: {score}%

Apply Here:
{job['url']}
"""

        alerts.append(alert)

    return alerts