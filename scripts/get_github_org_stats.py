import argparse
from datetime import datetime, timedelta
import pandas as pd
import numpy as np
from git_api import GitHubRepoRequest, GitHubOrg

# Repos to ignore
IGNORE_REPO_LIST = [
    "Agile-Methods-Training",
    "Agile-Training",
    "AgileGroup",
    "agile-training-workshop"
    "Best-In-Show-Client",
    "CapX",
    "carpentries-manchester",
    "issue_only",
    "Issue-Only",
    "latex-course",
    "r-tidyverse-intro",
    "r-shinysender",
    "RSESkillsGraph",
    "rse-how-to",
    "RSE-Team-Levelling-Up-Programme",
    "RSE-Repository-Template",
    "RSE-Team-Levelling-Up-Programme",
    "petshow-docker"
    "pet-show-planning",
    "programming_with_python",
    "python-intermediate-development",
    "Streamlit-App-Template",
    "testrepo",
    "training"
]

def main(token=None, start_date=None, end_date=None, verbose=0):
    """
    Main function to retrieve and print statistics for a GitHub repository and save to csv file.

    Parameters
    ----------
    token : str
        GitHub API token
    start_date : str
        Start date for commit activity, format YYYY-MM-DD
    end_date : str
        End date for commit activity, format YYYY-MM-DD
    verbose : int
        Verbosity level
    """
    # Get list of repos for a gitHub owner
    org = "UoMResearchIT"
    github_org = GitHubOrg(org=org, token=token)
    repos = github_org.get_repos()

    if verbose > 0:
        print(f"Number of repos: {len(repos)}")
        for repo in repos:
            print(f"Repo: {repo['name']}")

    # Set start and end date for commit activity, default to last year
    if start_date is None:
        start_date = datetime.now() - timedelta(days=365)
    else:
        start_date = datetime.strptime(start_date, "%Y-%m-%d")

    if end_date is None:
        end_date = datetime.now()
    else:
        end_date = datetime.strptime(end_date, "%Y-%m-%d")

    # Create DataFrames to store the statistics
    df_commits = pd.DataFrame() #index=pd.date_range(start=start_date, end=end_date, freq="M"))
    df_issues = pd.DataFrame() #index=pd.date_range(start=start_date, end=end_date, freq="M"))
    df_prs_raised = pd.DataFrame() #index=pd.date_range(start=start_date, end=end_date, freq="M"))
    df_prs_merged = pd.DataFrame() #index=pd.date_range(start=start_date, end=end_date, freq="M"))

    # Get activity for each repo
    for ir, repo in enumerate(repos):

        # Skip repo if repo name contains substring from ignore list
        ignore = False
        for ignore_str in IGNORE_REPO_LIST:
            if ignore_str in repo['name']:
                if verbose > 0:
                    print(f"{repo['name']} in ignore list, skipping.")
                ignore = True
                break
        if ignore:
            continue

        # Only get commit activity if repo has been commited since start_date
        last_push = datetime.strptime(repo["pushed_at"], "%Y-%m-%dT%H:%M:%SZ")
        if last_push < start_date:
            if verbose > 0:
                print(f"Last push {last_push} before {start_date}, skipping {repo['name']}")
            continue

        if verbose > 0:
            print(f"{ir+1}/{len(repos)}. Working on {repo['name']}")
        repo_request = GitHubRepoRequest(owner=github_org.org, repo=repo['name'], token=token)

        # Get activity report for repo
        activity_report = repo_request.get_monthly_activity_report(start_date=start_date, end_date=end_date)

        if len(activity_report) > 0:
            # create temporary DataFrame to store the statistics
            temp_df_commits = pd.DataFrame(
                {repo['name']: [activities['commits'] for month, activities in sorted(activity_report.items())]},
                index=[month for month, activities in sorted(activity_report.items())]
            )
            temp_df_issues = pd.DataFrame(
                {repo['name']: [activities['issues'] for month, activities in sorted(activity_report.items())]},
                index=[month for month, activities in sorted(activity_report.items())]
            )
            temp_df_prs_raised = pd.DataFrame(
                {repo['name']: [activities['prs_raised'] for month, activities in sorted(activity_report.items())]},
                index=[month for month, activities in sorted(activity_report.items())]
            )
            temp_df_prs_merged = pd.DataFrame(
                {repo['name']: [activities['prs_merged'] for month, activities in sorted(activity_report.items())]},
                index=[month for month, activities in sorted(activity_report.items())]
            )

            # Concatenate the temp DataFrame with the main DataFrame
            df_commits = pd.concat([df_commits, temp_df_commits], axis=1)
            df_issues = pd.concat([df_issues, temp_df_issues], axis=1)
            df_prs_raised = pd.concat([df_prs_raised, temp_df_prs_raised], axis=1)
            df_prs_merged = pd.concat([df_prs_merged, temp_df_prs_merged], axis=1)

    # Save the DataFrame to a csv file
    if verbose > 0:
        print("Saving statistics to file")
    df_commits.to_csv(f"../data/{github_org.org}_commit_stats.csv", na_rep="")
    df_issues.to_csv(f"../data/{github_org.org}_issue_stats.csv", na_rep="")
    df_prs_raised.to_csv(f"../data/{github_org.org}_prs_raised_stats.csv", na_rep="")
    df_prs_merged.to_csv(f"../data/{github_org.org}_prs_merged_stats.csv", na_rep="")

    return


if __name__ == "__main__":
    argparser = argparse.ArgumentParser()
    argparser.add_argument("--token", "-t", required=True)
    argparser.add_argument("--verbose", "-v", action="count", default=0)
    argparser.add_argument("--start_date", "-s", default=None, required=False)
    argparser.add_argument("--end_date", "-e", default=None, required=False)

    args = argparser.parse_args()
    main(token=args.token, start_date=args.start_date,
         end_date=args.end_date, verbose=args.verbose)
