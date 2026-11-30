# INF601 - Advanced Programming in Python
# Khaleed Hossain
# Hermes Lab
"""Print the correct answers so the agent's reports can be checked.

Run this on your own computer. Do not copy it into the agent's container.
"""
import csv
import re
from collections import Counter
from pathlib import Path

TASKS = Path(__file__).resolve().parent.parent / "tasks"


def main():
    """Print the expected numbers for each task."""
    log = (TASKS / "task1_logs" / "auth.log").read_text()
    failed = Counter(re.findall(r"Failed password for \S+ from (\S+)", log))
    attempts = Counter(re.findall(r"(?:Failed|Accepted) password for \S+ from (\S+)", log))
    users = Counter(re.findall(r"Failed password for (\S+) from", log))
    print("Task 2a (and skill check) - failed logins by IP")
    for ip, count in failed.most_common():
        rate = count / attempts[ip]
        print(f"  {ip}: {count} of {attempts[ip]} attempts ({rate:.0%} failed)")
    print(f"  total: {sum(failed.values())}")
    print("\nTask 2a - failed logins by user")
    for user, count in users.most_common():
        print(f"  {user}: {count}")

    with (TASKS / "task2_vulns" / "vulnerabilities.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    urgent = [r for r in rows
              if r["exploited"] == "yes" and r["cvss"] and float(r["cvss"]) >= 7.0]
    urgent.sort(key=lambda r: (-float(r["cvss"]), r["id"]))
    print("\nTask 2b - exploited with CVSS 7.0 or higher")
    for row in urgent:
        print(f"  {row['id']} {row['vendor'].title()} {row['cvss']}")
    print("  missing score:", ", ".join(r["id"] for r in rows if not r["cvss"]))

    kinds = Counter()
    for path in (TASKS / "task3_files").iterdir():
        match = re.match(r"type: (\w+)", path.read_text())
        if match:
            kinds[match.group(1)] += 1
    print("\nTask 2c - files per type")
    for kind, count in sorted(kinds.items()):
        print(f"  {kind}: {count}")


if __name__ == "__main__":
    main()
