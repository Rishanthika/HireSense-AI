from tools.github_fetcher import fetch_repositories
from tools.scorer import score_repositories


def run_curator(username, job_description):
    """
    Fetch repositories and rank them based on relevance to the job description.
    """

    repos = fetch_repositories(username)

    ranked_repos = score_repositories(repos, job_description)

    # return top 5 projects
    return ranked_repos[:5]