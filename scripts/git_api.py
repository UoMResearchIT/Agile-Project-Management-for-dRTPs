import requests
import time
from datetime import datetime, timedelta
from collections import defaultdict

GITHUB_URL = "https://api.github.com/"

class GitHubRequest():
    """
    abstract class containing method for performing GET request to GitHub API
    """
    def __init__(self):
        self.base_url = GITHUB_URL
        self.headers = {}

    def get_with_retry(self, endpoint):
        """
        Method to perform a GET request to the GitHub API.

        :param endpoint: API endpoint to query (e.g., '/stats/commit_activity')
        :return: JSON response from the API or None if the request fails
        """
        url = f"{self.base_url}{endpoint}"
        delay = 1
        while True:
            response = requests.get(url, headers=self.headers, timeout=10)

            if response.status_code == 200:
                return response.json()
            elif response.status_code == 202 and delay <= 8:
                print(f"{response.status_code}, delaying  {delay} second(s) before retrying")
                time.sleep(delay)  # delay before retrying
                delay *= 2
                continue
            else:
                print(f"Failed to retrieve data: {response.status_code}")
                return None

    def get_with_pagination(self, endpoint):
        """
        Method to perform a GET request to the GitHub API.

        :param endpoint: API endpoint to query (e.g., '/stats/commit_activity')
        :return: list of JSON response(s) from the API or None if the request fails
        """
        url = f"{self.base_url}{endpoint}"
        results = []
        delay = 1
        while url:
            response = requests.get(url, headers=self.headers, timeout=10)
            if response.status_code == 200:
                results.extend(response.json())
                # Check for pagination
                if 'next' in response.links:
                    url = response.links['next']['url']
                else:
                    url = None
            elif response.status_code == 202 and delay <= 8:
                print(f"{response.status_code}, delaying  {delay} second(s) before retrying")
                time.sleep(delay)  # delay before retrying
                delay *= 2
                continue
            else:
                print(f"Failed to retrieve data: {response.status_code}")
                break
        return results


class GitHubOrg(GitHubRequest):
    """
    Class for a GitHub organisation and retreive list of repositories for a given organisation
    """
    def __init__(self, org="UoMResearchIT", token=None):
        """
        Initialize the GitHubOrg object.

        :param org: The GitHub organisation from which to fetch repositories.
        :param token: Personal access token for GitHub API authentication (optional).
        """
        super().__init__()
        self.org = org
        self.token = token
        self.base_url = f"{GITHUB_URL}orgs/{org}/"
        self.headers = {
            "Authorization": f"token {token}" if token else None,
            "Accept": "application/vnd.github.v3+json"
        }

    def get_repos(self):
        """
        Get the list of all repositories (public and private) for the organization.

        :return: A list of dictionaries with repository information.
        """
        repos = self.get_with_pagination('repos')
        if repos:
            return repos
        else:
            return []
        # return [repo['name'] for repo in repos]

    def get_members(self):
        """
        Get a list of members in an organisation

        : return : A list of usernames
        """
        data = self.get_with_pagination('members')

        if data:
            return [member['login'] for member in data]
        else:
            return []

    def get_repo_contributors(self, repos=None, verbose=0):
        """
        Get list of dictionaries, where keys are names of repos linking to list of
        contributors for each repo

        TODO: Add catch to only get contributors for repos active in last year

        : return : A list of dictionaries linking repos to lists of contributor usernames
        """
        if repos is None:
            repos = self.get_repos()

        repo_contributors = {}

        for repo in repos:
            if verbose > 0:
                print(f"Retreiving contributors for {repo['name']}")
            repo_request = GitHubRepoRequest(owner=self.org, repo=repo['name'], token=self.token)
            repo_contributors[repo['name']] = repo_request.get_contributors()
            # repo_contributors.append({repo['name']: repo_request.get_contributors()})

        return repo_contributors


class GitHubRepoRequest(GitHubRequest):
    """Simple class for interacting with github REST API
    https://docs.github.com/en/rest/metrics/statistics?apiVersion=2022-11-28

    got a bit of help from ChatGPT, prompt:
    'python class for accessing the GitHub API and extractign usage statistics for a repo'
    """

    def __init__(self, owner="UoMResearchIT", repo="Agile-Methods-Training",
                 token=None):
        super().__init__()
        self.owner = owner
        self.repo = repo
        self.token = token
        self.base_url = f"{GITHUB_URL}repos/{owner}/{repo}"
        self.headers = {
            "Authorization": f"token {token}" if token else None,
            "Accept": "application/vnd.github.v3+json"
        }

    def get_n_forks(self):
        """
        Get the number of forks for the repository.

        :return: Number of forks
        """
        data = self.get_with_retry("")
        return data.get('forks_count', 0) if data else 0

    def get_issues(self):
        """
        Get all issues in a specific repository by date.

        :return: A list of issue creation dates.
        """
        issues = self.get_with_pagination("/issues")
        return [
            datetime.strptime(issue['created_at'], "%Y-%m-%dT%H:%M:%SZ")
            for issue in issues
        ]

    def get_n_pull_requests(self, state="all"):
        """
        Get the number of pull requests for the repository.

        state: str (default: "all"), can be one of "open", "closed", or "all"

        :return: Number of pull requests
        """
        data = self.get_with_retry(f"/pulls?state={state}")
        return len(data) if data else 0

    def get_pull_requests(self, state="all"):
        """
        Get pull requests in a specific repository by date.

        :param state: str (default: "all"), can be one of "open", "closed", or "all"
        :return: A tuple of lists (PR creation dates, PR merge dates).
        """
        endpoint = f"/pulls?state={state}"
        pull_requests = self.get_with_pagination(endpoint)
        pr_created_dates = []
        pr_merged_dates = []
        for pr in pull_requests:
            pr_created_dates.append(datetime.strptime(pr['created_at'], "%Y-%m-%dT%H:%M:%SZ"))
            if pr.get('merged_at'):
                pr_merged_dates.append(datetime.strptime(pr['merged_at'], "%Y-%m-%dT%H:%M:%SZ"))
        return pr_created_dates, pr_merged_dates

    def get_commits(self):
        """
        Get all commits in a specific repository by date.

        :return: A list of commit dates.
        """
        commits = self.get_with_pagination("/commits")
        return [
            datetime.strptime(commit['commit']['author']['date'], "%Y-%m-%dT%H:%M:%SZ")
            for commit in commits
        ]

    def get_commit_activity(self):
        """
        Get the weekly commit activity for the repository.

        :return: List of weekly commit counts (52 entries for the past year)
        """
        data = self.get_with_retry("/stats/commit_activity")
        if data:
            # return [week['total'] for week in data]
            return data
        else:
            return []

    def get_contributors(self):
        """
        Get list of contributors for the repository.

        :return: List of contributors
        """
        data = self.get_with_retry("/contributors")
        if data:
            return [contributor['login'] for contributor in data] 
        else:
            return []

    def get_languages(self):
        """
        Get the languages used in the repository.

        :return: List of languages
        """
        data = self.get_with_retry("/languages")
        if data:
            return list(data.keys())
        else:
            return []

    def get_monthly_activity_report(self, start_date=None, end_date=None):
        """
        Generate a month-by-month activity report for the repo.

        :param start_date: The start date for the report (default: 1 year ago)
        :param end_date: The end date for the report (default: today)
        :return: A tuple of dictionaries with months as keys
            (commit counts, issue counts, PR creation counts, PR merge counts)
        """
        # Default to last year if no start or end date provided
        if start_date is None:
            start_date = datetime.now() - timedelta(days=365)
        if end_date is None:
            end_date = datetime.now()

        activity_report = defaultdict(
            lambda: {'commits': 0, 'issues': 0, 'prs_raised': 0, 'prs_merged': 0}
        )

        # Get commits
        commit_dates = self.get_commits()
        for commit_date in commit_dates:
            if commit_date >= start_date and commit_date <= end_date:
                month_key = commit_date.strftime('%Y-%m')
                activity_report[month_key]['commits'] += 1

        # Get issues
        issue_dates = self.get_issues()
        for issue_date in issue_dates:
            if issue_date >= start_date and issue_date <= end_date:
                month_key = issue_date.strftime('%Y-%m')
                activity_report[month_key]['issues'] += 1

        # Get pull requests
        pr_created_dates, pr_merged_dates = self.get_pull_requests()
        for pr_date in pr_created_dates:
            if pr_date >= start_date and pr_date <= end_date:
                month_key = pr_date.strftime('%Y-%m')
                activity_report[month_key]['prs_raised'] += 1
        for pr_date in pr_merged_dates:
            if pr_date >= start_date and pr_date <= end_date:
                month_key = pr_date.strftime('%Y-%m')
                activity_report[month_key]['prs_merged'] += 1

        # Convert defaultdict to regular dict for output
        return dict(activity_report)


class GitHubUserActivity(GitHubRequest):
    """
    Class made by chatGPT, prompt:
    'a report for a user's activity on a particular organisation, e.g. all of their commits,
    issues raised, PRs raised, and merged etc on a month by month basis for the last year'
    """
    def __init__(self, organization, username, token):
        """
        Initialize the GitHubUserActivity object.

        :param organization: The GitHub organization name.
        :param username: The GitHub username for which to track activity.
        :param token: Personal access token with the `repo` and `read:org` scopes.
        """
        super().__init__()
        self.organization = organization
        self.username = username
        self.token = token
        self.headers = {
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github.v3+json"
        }
        self.base_url = f"{GITHUB_URL}"

    def get_commits(self, repo_name):
        """
        Get all commits made by the user in a specific repository.

        :param repo_name: The name of the repository.
        :return: A list of commit dates.
        """
        endpoint = f"/repos/{self.organization}/{repo_name}/commits?author={self.username}"
        commits = self.get_with_pagination(endpoint)
        return [
            datetime.strptime(
                commit['commit']['author']['date'], "%Y-%m-%dT%H:%M:%SZ"
            ) for commit in commits
        ]

    def get_issues(self, repo_name):
        """
        Get all issues raised by the user in a specific repository.

        :param repo_name: The name of the repository.
        :return: A list of issue creation dates.
        """
        endpoint = f"/repos/{self.organization}/{repo_name}/issues?creator={self.username}"
        issues = self.get_with_pagination(endpoint)
        return [datetime.strptime(issue['created_at'], "%Y-%m-%dT%H:%M:%SZ") for issue in issues]

    def get_pull_requests(self, repo_name):
        """
        Get all pull requests raised by the user in a specific repository.

        :param repo_name: The name of the repository.
        :return: A tuple of lists (PR creation dates, PR merge dates).
        """
        endpoint = f"/repos/{self.organization}/{repo_name}/pulls?state=all"
        pull_requests = self.get_with_pagination(endpoint)
        pr_created_dates = []
        pr_merged_dates = []
        for pr in pull_requests:
            if pr['user']['login'] != self.username:
                continue
            pr_created_dates.append(datetime.strptime(pr['created_at'], "%Y-%m-%dT%H:%M:%SZ"))
            if pr.get('merged_at'):
                pr_merged_dates.append(datetime.strptime(pr['merged_at'], "%Y-%m-%dT%H:%M:%SZ"))
        return pr_created_dates, pr_merged_dates

    def contributed_repos(self, repo_contributors=None):
        """
        Get a list of repositories the user has contributed to.

        :return: A list of repository names.
        """
        if repo_contributors is None:
            # Only generate dict of contributors if not provided
            github_org = GitHubOrg(self.organization, self.token)
            repo_contributors = github_org.get_repo_contributors()

        return [
            repo_name for repo_name, contributors in repo_contributors.items() if self.username in contributors
        ]

    def get_monthly_activity_report(self, repo_contributors=None, start_date=None, end_date=None):
        """
        Generate a month-by-month activity report for the user.

        :param repo_contributors: A dictionary linking repositories to contributors
            (default: None, will be generated if not provided, which is **slower**)
        :param start_date: The start date for the report (default: 1 year ago)
        :param end_date: The end date for the report (default: today)
        :return: A dictionary with months as keys and activity counts as values.
        """
        activity_report = defaultdict(
            lambda: {'commits': 0, 'issues': 0, 'prs_raised': 0, 'prs_merged': 0}
        )
        # Default to last year if no start or end date provided
        if start_date is None:
            start_date = datetime.now() - timedelta(days=365)
        if end_date is None:
            end_date = datetime.now()

        if repo_contributors is None:
            # Only generate dict of contributors if not provided
            github_org = GitHubOrg(self.organization, self.token)
            repo_contributors = github_org.get_repo_contributors()

        # Get list of repos user has contributed to and loop through them
        contributed_repos = self.contributed_repos(repo_contributors)
        for repo_name in contributed_repos:
            # Get commits
            for commit_date in self.get_commits(repo_name):
                if commit_date >= start_date and commit_date <= end_date:
                    month_key = commit_date.strftime('%Y-%m')
                    activity_report[month_key]['commits'] += 1

            # Get issues
            for issue_date in self.get_issues(repo_name):
                if issue_date >= start_date and issue_date <= end_date:
                    month_key = issue_date.strftime('%Y-%m')
                    activity_report[month_key]['issues'] += 1

            # Get pull requests
            pr_created_dates, pr_merged_dates = self.get_pull_requests(repo_name)
            for pr_date in pr_created_dates:
                if pr_date >= start_date and pr_date <= end_date:
                    month_key = pr_date.strftime('%Y-%m')
                    activity_report[month_key]['prs_raised'] += 1
            for pr_date in pr_merged_dates:
                if pr_date >= start_date and pr_date <= end_date:
                    month_key = pr_date.strftime('%Y-%m')
                    activity_report[month_key]['prs_merged'] += 1

        # Convert defaultdict to regular dict for output
        return dict(activity_report)
