#!/usr/bin/env python3
"""github_user.py - look up a GitHub user via the public REST API.

Usage: python3 github_user.py [username]      (default: octocat)
Equivalent curl: curl -s -H "Accept: application/vnd.github+json" https://api.github.com/users/octocat
"""
import argparse
import sys

import requests

API_URL = "https://api.github.com/users/{}"
TIMEOUT = 10  # seconds


def fetch_user(username: str) -> dict:
    """Call the API and return the parsed JSON. Raise RuntimeError on any failure."""
    url = API_URL.format(username)
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "cybershelter-week3"}
    try:
        response = requests.get(url, headers=headers, timeout=TIMEOUT)
    except requests.exceptions.Timeout:
        raise RuntimeError(f"request timed out after {TIMEOUT}s")
    except requests.exceptions.ConnectionError:
        raise RuntimeError("could not connect - check your network / DNS")

    if response.status_code == 404:
        raise RuntimeError(f"user '{username}' not found (404)")
    if response.status_code == 403:
        raise RuntimeError("forbidden (403) - probably the API rate limit (60 requests/hour unauthenticated)")
    if response.status_code != 200:
        raise RuntimeError(f"unexpected status code {response.status_code}")

    try:
        return response.json()
    except ValueError:
        raise RuntimeError("response was not valid JSON")


def print_report(data: dict) -> None:
    """Print 5 selected fields; .get() avoids a crash if a field is missing."""
    fields = [
        ("Login", data.get("login")),
        ("Name", data.get("name")),
        ("Public repos", data.get("public_repos")),
        ("Followers", data.get("followers")),
        ("Account created", data.get("created_at")),
    ]
    print("GitHub user report")
    print("-" * 40)
    for label, value in fields:
        print(f"{label:<16}: {value if value is not None else 'N/A'}")
    print("-" * 40)


def main() -> int:
    parser = argparse.ArgumentParser(description="Show 5 fields for a GitHub user from the public API.")
    parser.add_argument("username", nargs="?", default="octocat", help="GitHub username (default: octocat)")
    args = parser.parse_args()

    if not args.username.strip():
        print("Error: username cannot be empty", file=sys.stderr)
        return 1
    try:
        data = fetch_user(args.username.strip())
    except RuntimeError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1

    print_report(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
