# GitHub Repository Age Checker

This Python script allows you to get information about the age of a GitHub repository, including the first commit date and repository creation date.

## Features

- Gets the first commit date of the repository
- Gets the repository creation date
- Calculates age in years, months and days
- Uses GitHub public API (no authentication required)
- Shows detailed and formatted information

## Installation

1. Make sure you have Python 3.6+ installed
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

```bash
python github_repo_age.py <repository_url>
```

### Examples

```bash
# Analyze n8n repository
python github_repo_age.py https://github.com/n8n-io/n8n

# Analyze any public repository
python github_repo_age.py https://github.com/owner/repo-name
```

## Example Output

```
Analyzing repository: n8n-io/n8n
--------------------------------------------------
Getting first commit information...
First commit: 2021-12-06 10:03:39 UTC
Age since first commit: 3 years, 8 months, 5 days

Getting repository creation information...
Repository created: 2019-06-22 09:24:21 UTC
Repository age: 6 years, 2 months, 3 days

Note: First commit is later than repository creation
```

## Notes

- The script uses GitHub's public API, which has rate limiting
- Works only with public repositories
- If you need to analyze private repositories, you'll need to configure a personal access token

## Dependencies

- `requests`: For making HTTP requests to GitHub API
- `datetime`: For date handling (included in Python standard library)
- `urllib.parse`: For URL parsing (included in Python standard library) 