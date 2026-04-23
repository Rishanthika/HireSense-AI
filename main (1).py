from agents.curator_agent import run_curator
from agents.skill_gap_agent import analyze_skill_gap
from agents.skill_gap_agent import learning_recommendations

from tools.writer import generate_description
from tools.designer import generate_portfolio
from tools.resume_generator import generate_resume
from tools.profile_fetcher import fetch_profile
from tools.skill_gap_report import generate_skill_gap_report


# ---------------- USER INPUT ----------------

username = input("Enter GitHub Username: ")
target_role = input("Enter Target Job Role: ")


# ---------------- AUTO JOB DESCRIPTION GENERATION ----------------

job_description = f"""
Looking for a {target_role} skilled in Python,
Machine Learning, Deep Learning, NLP,
Data Analysis, AI deployment, and modern AI frameworks.
"""


# ---------------- FETCH PROFILE ----------------

profile = fetch_profile(username)

print("\nGitHub Profile Info:")
print(profile)


# ---------------- CURATOR AGENT ----------------

top_projects = run_curator(username, job_description)


# ---------------- GENERATE PROJECT DESCRIPTIONS ----------------

portfolio_projects = []

for repo in top_projects:

    description = generate_description(repo)

    repo["description"] = description
    portfolio_projects.append(repo)


# ---------------- SKILL GAP AGENT ----------------

skills, gaps = analyze_skill_gap(portfolio_projects, target_role)

print("\nDetected Skills:")
print(", ".join(sorted(skills)))

print("\nMissing Skills for", target_role)
print(", ".join(sorted(gaps)))


# ---------------- LEARNING RECOMMENDATIONS ----------------

recommendations = learning_recommendations(gaps)

generate_skill_gap_report(
    username,
    target_role,
    skills,
    gaps,
    recommendations
)

print("\nSuggested Learning:")

for r in recommendations:
    print("-", r)


# ---------------- PORTFOLIO GENERATION ----------------

generate_portfolio(portfolio_projects, profile)


# ---------------- RESUME GENERATION ----------------

generate_resume(portfolio_projects, username, profile)
