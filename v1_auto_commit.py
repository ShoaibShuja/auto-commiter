import os
import random
import subprocess
from datetime import datetime, timedelta


# ==========================
# تنظیمات
# ==========================

START_DATE = "2025-04-25"
END_DATE = "2026-06-02"

COMMITS_PER_DAY_MIN = 1
COMMITS_PER_DAY_MAX = 7

BRANCH_NAME = "main"

FILE_NAME = "activity_log.txt"


# ==========================
# helper functions
# ==========================

def run_command(command, env=None):
    result = subprocess.run(
        command,
        shell=True,
        text=True,
        capture_output=True,
        env=env
    )

    if result.returncode != 0:
        print("Error:", result.stderr)

    return result


def daterange(start_date, end_date):
    current = start_date
    while current <= end_date:
        yield current
        current += timedelta(days=1)


def random_time_for_day(day):
    hour = random.randint(8, 23)
    minute = random.randint(0, 59)
    second = random.randint(0, 59)

    return datetime(
        day.year,
        day.month,
        day.day,
        hour,
        minute,
        second
    )


# ==========================
# شروع
# ==========================

start = datetime.strptime(START_DATE, "%Y-%m-%d")
end = datetime.strptime(END_DATE, "%Y-%m-%d")

total_commits = 0

for day in daterange(start, end):

    commits_today = random.randint(
        COMMITS_PER_DAY_MIN,
        COMMITS_PER_DAY_MAX
    )

    for _ in range(commits_today):

        commit_datetime = random_time_for_day(day)

        # تغییر فایل برای commit واقعی
        with open(FILE_NAME, "a", encoding="utf-8") as f:
            f.write(
                f"Update: {commit_datetime.isoformat()}\n"
            )

        run_command("git add .")

        env = os.environ.copy()

        formatted_date = commit_datetime.strftime(
            "%Y-%m-%dT%H:%M:%S"
        )

        env["GIT_AUTHOR_DATE"] = formatted_date
        env["GIT_COMMITTER_DATE"] = formatted_date

        message = f"Update {formatted_date}"

        run_command(
            f'git commit -m "{message}"',
            env=env
        )

        total_commits += 1

print(f"Created {total_commits} commits")

# Push
run_command(f"git push origin {BRANCH_NAME}")

print("Done pushing.")
