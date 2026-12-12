import os
import random
import subprocess
from datetime import datetime, timedelta

from tqdm import tqdm


# =====================================
# Global settings
# =====================================

START_DATE = "2023-06-11"
END_DATE = "2026-06-03"

BRANCH_NAME = "main"
FILE_NAME = "activity_log.txt"


# =====================================
# Default weekday settings
# Monday=0 ... Sunday=6
# =====================================

DAY_SETTINGS = {

    # Monday
    0: {
        "options": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
        "weights": [3, 2, 4, 6, 8, 10, 12, 14, 12, 10, 8, 6, 4, 2]
    },

    # Tuesday
    1: {
        "options": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
        "weights": [3, 2, 4, 6, 8, 10, 12, 14, 12, 10, 8, 6, 4, 2]
    },

    # Wednesday
    2: {
        "options": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
        "weights": [3, 2, 4, 6, 8, 10, 12, 14, 12, 10, 8, 6, 4, 2]
    },

    # Thursday
    3: {
        "options": [0, 1, 2, 3, 4, 5, 6, 7, 8],
        "weights": [5, 8, 12, 15, 18, 18, 12, 8, 4]
    },

    # Friday
    4: {
        "options": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "weights": [45, 20, 10, 7, 5, 4, 3, 2, 2, 1, 1]
    },

    # Saturday
    5: {
        "options": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "weights": [3, 5, 8, 12, 15, 18, 15, 12, 8, 4, 2]
    },

    # Sunday
    6: {
        "options": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "weights": [3, 5, 8, 12, 15, 18, 15, 12, 8, 4, 2]
    }
}


# =====================================
# Custom date periods
# Override weekday settings
# =====================================

PERIOD_SETTINGS = [

    # Eid al-Adha 2023
    {
        "from": "2023-06-26",
        "to": "2023-07-01",

        "options": [0, 1, 2, 3],
        "weights": [60, 20, 10, 10]
    },

    # Eid al-Fitr 2024
    {
        "from": "2024-04-10",
        "to": "2024-04-13",

        "options": [0, 1, 2, 3, 5],
        "weights": [50, 20, 10, 10, 10]
    },

    # Eid al-Adha 2024
    {
        "from": "2024-06-16",
        "to": "2024-06-20",

        "options": [0, 1, 2, 3, 4],
        "weights": [50, 20, 10, 10, 10]
    },

    # Eid al-Fitr 2025
    {
        "from": "2025-03-30",
        "to": "2025-04-02",

        "options": [0, 1, 2, 3],
        "weights": [60, 20, 10, 10]
    },

    # Eid al-Adha 2025
    {
        "from": "2025-06-06",
        "to": "2025-06-10",

        "options": [0, 1, 2, 3],
        "weights": [60, 20, 10, 10]
    },

    # Eid al-Fitr 2026
    {
        "from": "2026-03-19",
        "to": "2026-03-22",

        "options": [0, 1, 2, 3],
        "weights": [60, 20, 10, 10]
    },

    # Eid al-Adha 2026
    {
        "from": "2026-05-26",
        "to": "2026-05-30",

        "options": [0, 1, 2, 3],
        "weights": [60, 20, 10, 10]
    },
]


# =====================================
# Helper functions
# =====================================

def run_command(command, env=None):
    result = subprocess.run(
        command,
        shell=True,
        text=True,
        capture_output=True,
        env=env
    )

    if result.returncode != 0:
        print(f"\nError executing command:\n{command}")
        print(result.stderr)

    return result


def daterange(start_date, end_date):
    current = start_date

    while current <= end_date:
        yield current
        current += timedelta(days=1)


def get_commits_for_day(day):
    """
    Check custom periods first.
    If no period matches, use weekday settings.
    """

    for period in PERIOD_SETTINGS:

        period_start = datetime.strptime(
            period["from"],
            "%Y-%m-%d"
        )

        period_end = datetime.strptime(
            period["to"],
            "%Y-%m-%d"
        )

        if period_start <= day <= period_end:

            return random.choices(
                period["options"],
                weights=period["weights"],
                k=1
            )[0]

    config = DAY_SETTINGS[day.weekday()]

    return random.choices(
        config["options"],
        weights=config["weights"],
        k=1
    )[0]


def random_time_for_day(day):
    """
    Generate a realistic commit time.
    """

    hour = random.choices(
        population=list(range(8, 24)),
        weights=[
            1,   # 08
            2,   # 09
            4,   # 10
            6,   # 11
            8,   # 12
            10,  # 13
            12,  # 14
            12,  # 15
            12,  # 16
            10,  # 17
            8,   # 18
            6,   # 19
            5,   # 20
            4,   # 21
            3,   # 22
            2    # 23
        ],
        k=1
    )[0]

    return datetime(
        day.year,
        day.month,
        day.day,
        hour,
        random.randint(0, 59),
        random.randint(0, 59)
    )


# =====================================
# Main
# =====================================

start = datetime.strptime(
    START_DATE,
    "%Y-%m-%d"
)

end = datetime.strptime(
    END_DATE,
    "%Y-%m-%d"
)

total_commits = 0

# Build commit plan first
# This ensures tqdm knows the exact total

commit_plan = []

for day in daterange(start, end):
    commits_today = get_commits_for_day(day)

    commit_plan.append(
        (day, commits_today)
    )

estimated_total = sum(
    commits_today
    for _, commits_today in commit_plan
)

print(f"Planned commits: {estimated_total}")

progress = tqdm(
    total=estimated_total,
    desc="Creating commits",
    unit="commit",
    colour="green"
)

for day, commits_today in commit_plan:

    if commits_today == 0:
        continue

    commit_times = sorted(
        [
            random_time_for_day(day)
            for _ in range(commits_today)
        ]
    )

    for commit_datetime in commit_times:

        with open(
            FILE_NAME,
            "a",
            encoding="utf-8"
        ) as file:

            file.write(
                f"Update: {commit_datetime.isoformat()}\n"
            )

        run_command("git add .")

        env = os.environ.copy()

        formatted_date = commit_datetime.strftime(
            "%Y-%m-%dT%H:%M:%S"
        )

        env["GIT_AUTHOR_DATE"] = formatted_date
        env["GIT_COMMITTER_DATE"] = formatted_date

        commit_message = (
            f"Update {formatted_date}"
        )

        result = run_command(
            f'git commit -m "{commit_message}"',
            env=env
        )

        if result.returncode == 0:
            total_commits += 1

            progress.update(1)

            progress.set_postfix(
                created=total_commits
            )

progress.close()

print(f"\nCreated {total_commits} commits")

print("\nPushing to remote repository...")

run_command(
    f"git push origin {BRANCH_NAME}"
)

print("Done pushing.")
