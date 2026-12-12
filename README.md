# GitHub Activity Generator 

A Python-based GitHub activity generator that creates commits with custom dates and automatically pushes them to your repository.

This project allows you to:

- Generate commits across a custom date range
- Configure commit activity by weekday
- Override weekday behavior using custom date periods
- Generate realistic commit timestamps
- Automatically push generated commits to GitHub
- Monitor progress using a live progress bar

---

# Requirements

Before using this project, make sure the following software is installed:

- Python 3.10 or newer
- Git
- A GitHub account
- A GitHub repository

Check your installation:

```bash
python --version
git --version
```

---

# GitHub Account Setup

## If You Are Already Logged Into GitHub

If Git is already authenticated with the GitHub account you want to use, you can skip the credential removal step and continue directly to the project setup.

---

## If You Want To Use Another GitHub Account

If GitHub is already logged in with a different account and you want to switch to another account, remove the saved credentials first:

```bash
cmdkey /delete:git:https://github.com
```

After that, configure Git with the desired GitHub account:

```bash
git config user.name "YOUR_GITHUB_USERNAME"
git config user.email "YOUR_EMAIL"
```

Example:

```bash
git config user.name "romalromali675-netizen"
git config user.email "romalromali675@gmail.com"
```

Verify the configuration:

```bash
git config user.name
git config user.email
```

Expected output:

```text
romalromali675-netizen
romalromali675@gmail.com
```

---

# Repository Setup

## Option 1: Existing Repository

Clone your repository:

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

Move into the project directory:

```bash
cd YOUR_REPOSITORY
```

---

## Option 2: New Repository

Initialize Git:

```bash
git init
```

Set the default branch:

```bash
git branch -M main
```

Add the remote repository:

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

Verify:

```bash
git remote -v
```

Example output:

```text
origin  https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git (fetch)
origin  https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git (push)
```

---

# Create Virtual Environment

Create a virtual environment:

```bash
python -m venv venv
```

Activate it.

## Windows

```bash
venv\Scripts\activate
```

## Linux / macOS

```bash
source venv/bin/activate
```

After activation you should see something similar to:

```text
(venv)
```

at the beginning of your terminal line.

---

# Install Dependencies

Install all required packages:

```bash
pip install -r requirements.txt
```

If you are installing manually:

```bash
pip install tqdm
```

---

# Configure the Script

Open:

```text
v3_auto_commit.py
```

---

## Configure Date Range

Set the start and end dates:

```python
START_DATE = "2025-04-25"
END_DATE = "2026-06-01"
```

The script will generate commits between these dates.

---

## Configure Weekday Activity

The default activity behavior is controlled by:

```python
DAY_SETTINGS
```

Example:

```python
DAY_SETTINGS = {
    0: {
        "options": [0, 1, 2, 3, 4],
        "weights": [5, 10, 20, 30, 35]
    }
}
```

Where:

- `options` = possible number of commits
- `weights` = probability weight of each option

---

## Configure Custom Periods

You can override weekday behavior for specific periods.

Example:

```python
PERIOD_SETTINGS = [
    {
        "from": "2025-06-01",
        "to": "2025-06-30",

        "options": [0, 1, 2, 3],
        "weights": [50, 25, 15, 10]
    }
]
```

This means:

Between June 1 and June 30, 2025, the script will ignore weekday settings and use the specified custom configuration instead.

You can add as many custom periods as needed.

---

# Running the Script

Run:

```bash
python v3_auto_commit.py
```

Example:

```bash
python v3_auto_commit.py
```

---

# Progress Bar

While commits are being generated, a progress bar will appear:

```text
Creating commits: 73%|███████████████▎| 1450/1980
```

The progress bar shows:

- Percentage completed
- Current commit count
- Total commit count
- Commit generation progress

---

# Automatic Push

After all commits are created, the script automatically executes:

```bash
git push origin main
```

You will see:

```text
Pushing to remote repository...
Done pushing.
```

---

# First Authentication

If this is the first push from your machine, GitHub may ask you to authenticate.

Complete the login process using:

- Browser authentication
- Personal Access Token (PAT)
- Git Credential Manager

depending on your Git setup.

---

# Important Information

## Commit Dates

The script modifies:

```text
GIT_AUTHOR_DATE
GIT_COMMITTER_DATE
```

to create commits on specific dates.

Therefore GitHub activity graphs will display commits according to those generated dates.

---

## Repository Creation Date

GitHub does NOT allow changing:

```text
Repository Creation Date
```

The repository creation date is permanently managed by GitHub.

Only commit dates can be customized.

---

## Existing Commits

The script appends data into:

```text
activity_log.txt
```

and creates commits continuously.

If you want a clean repository, start with an empty repository before running the script.

---

# Typical Workflow

If you are using a new GitHub account:

```bash
cmdkey /delete:git:https://github.com

git config user.name "romalromali675-netizen"
git config user.email "romalromali675@gmail.com"

git init

git branch -M main

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python v3_auto_commit.py
```

---

# Troubleshooting

## Wrong GitHub Account Is Being Used

Remove stored credentials:

```bash
cmdkey /delete:git:https://github.com
```

Configure the correct account:

```bash
git config user.name "YOUR_USERNAME"
git config user.email "YOUR_EMAIL"
```

Push again:

```bash
git push origin main
```

GitHub will request authentication again.

---

## Verify Current Git Configuration

```bash
git config user.name
git config user.email
```

---

## Verify Remote Repository

```bash
git remote -v
```

---

# License

This project is provided for educational and personal use.

Use responsibly and ensure compliance with GitHub Terms of Service.
