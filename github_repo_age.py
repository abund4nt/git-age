#!/usr/bin/env python3
"""
Script to get the first commit date and age of a GitHub repository.
Usage: python github_repo_age.py <github_repo_url>
Example: python github_repo_age.py https://github.com/n8n-io/n8n
"""

import sys
import requests
from datetime import datetime
import re
from urllib.parse import urlparse

def extract_repo_info(url):
    """Extract owner and repo name from GitHub URL."""
    url = url.rstrip('/').replace('.git', '')
    
    parsed = urlparse(url)
    
    path_parts = parsed.path.strip('/').split('/')
    
    if len(path_parts) >= 2:
        owner = path_parts[0]
        repo = path_parts[1]
        return owner, repo
    else:
        raise ValueError("Invalid GitHub repository URL format")

def get_first_commit_date(owner, repo):
    """Get the first commit date using GitHub API."""
    url = f"https://api.github.com/repos/{owner}/{repo}/commits"
    
    try:
        response = requests.get(url, params={'per_page': 100})
        response.raise_for_status()
        
        commits = response.json()
        
        if not commits:
            return None
        
        if len(commits) == 100:
            for page in range(1000, 0, -100):
                try:
                    response = requests.get(url, params={'per_page': 100, 'page': page})
                    response.raise_for_status()
                    page_commits = response.json()
                    
                    if page_commits:
                        commits = page_commits
                        break
                except:
                    continue
        
        oldest_commit = commits[-1]
        commit_date_str = oldest_commit['commit']['author']['date']
        
        return datetime.fromisoformat(commit_date_str.replace('Z', '+00:00'))
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching repository data: {e}")
        return None

def get_repository_info(owner, repo):
    """Get repository creation date using GitHub API."""
    url = f"https://api.github.com/repos/{owner}/{repo}"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        repo_data = response.json()
        created_at_str = repo_data['created_at']
        
        return datetime.fromisoformat(created_at_str.replace('Z', '+00:00'))
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching repository info: {e}")
        return None

def calculate_age(date):
    """Calculate age from a date."""
    now = datetime.now(date.tzinfo)
    age = now - date
    
    years = age.days // 365
    months = (age.days % 365) // 30
    days = age.days % 30
    
    return years, months, days

def format_age(years, months, days):
    """Format age in a human-readable way."""
    parts = []
    
    if years > 0:
        parts.append(f"{years} year{'s' if years != 1 else ''}")
    if months > 0:
        parts.append(f"{months} month{'s' if months != 1 else ''}")
    if days > 0 or (years == 0 and months == 0):
        parts.append(f"{days} day{'s' if days != 1 else ''}")
    
    return ", ".join(parts)

def main():
    if len(sys.argv) != 2:
        print("Usage: python github_repo_age.py <github_repo_url>")
        print("Example: python github_repo_age.py https://github.com/n8n-io/n8n")
        sys.exit(1)
    
    repo_url = sys.argv[1]
    
    try:
        owner, repo = extract_repo_info(repo_url)
        print(f"Analyzing repository: {owner}/{repo}")
        print("-" * 50)
        
        print("Getting first commit information...")
        first_commit_date = get_first_commit_date(owner, repo)
        
        if first_commit_date:
            first_years, first_months, first_days = calculate_age(first_commit_date)
            print(f"First commit: {first_commit_date.strftime('%Y-%m-%d %H:%M:%S UTC')}")
            print(f"Age since first commit: {format_age(first_years, first_months, first_days)}")
        else:
            print("Could not retrieve first commit date")
        
        print()
        
        print("Getting repository creation information...")
        repo_created_date = get_repository_info(owner, repo)
        
        if repo_created_date:
            repo_years, repo_months, repo_days = calculate_age(repo_created_date)
            print(f"Repository created: {repo_created_date.strftime('%Y-%m-%d %H:%M:%S UTC')}")
            print(f"Repository age: {format_age(repo_years, repo_months, repo_days)}")
        else:
            print("Could not retrieve repository creation date")
        
        if first_commit_date and repo_created_date:
            print()
            if first_commit_date < repo_created_date:
                print("Note: First commit is earlier than repository creation (possibly a migrated repository)")
            elif first_commit_date > repo_created_date:
                print("Note: First commit is later than repository creation")
            else:
                print("Note: First commit coincides with repository creation")
        
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 