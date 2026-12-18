import argparse
import json
from git_api import GitHubOrg


def main(token=None, verbose=0):
    """
    Main function to retrieve contributors for every repo in an organisation and save to json
    """

    # Get list of repos for a gitHub organisation
    org = "UoMResearchIT"
    github_org = GitHubOrg(org=org, token=token)
    repos = github_org.get_repos()
    if verbose > 0:
        for repo in repos:
            for key, item in repo.items():
                print(f"{key}: {item}")
            print("\n")
            break

    # Make dict of contributors for every repo
    repo_contributors = github_org.get_repo_contributors(repos=repos, verbose=verbose)

    # Write to json
    json_str = json.dumps(repo_contributors, indent=4)
    if verbose > 0:
        print(json_str)
    with open(f"../data/{org}_repo_contributors.json", 'w') as fp:
        fp.write(json_str)


if __name__ == "__main__":
    argparser = argparse.ArgumentParser()
    argparser.add_argument("--token", "-t", required=True)
    argparser.add_argument("--verbose", "-v", action="count", default=0)

    args = argparser.parse_args()
    main(token=args.token, verbose=args.verbose)
