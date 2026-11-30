# INF601 - Advanced Programming in Python
# Khaleed Hossain
# Hermes Lab
"""Print the correct answers so the agent's reports can be checked.

Run this on your own computer. Do not copy it into the agent's container.
"""
import csv
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

TASKS = Path(__file__).resolve().parent.parent / "tasks"


def read_csv(name):
    """Read one of the task CSV files as a list of dictionaries."""
    with (TASKS / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def top_vendors(rows):
    """Return the five most frequent vendors, ties broken by name."""
    counts = Counter(row["vendorProject"] for row in rows)
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:5]


def main():
    """Print the expected numbers for the skill and the three tasks."""
    rows = read_csv("kev_recent.csv")
    as_of = (TASKS / "as_of.txt").read_text().strip()

    print(f"As of {as_of}")
    print("\nSkill - watchlist matches (ransomware first, then newest)")
    for watch in read_csv("watchlist.csv"):
        matches = [r for r in rows
                   if r["vendorProject"].lower() == watch["vendor"].lower()
                   and watch["product"].lower() in r["product"].lower()]
        matches.sort(key=lambda r: r["cveID"])
        matches.sort(key=lambda r: r["dateAdded"], reverse=True)
        matches.sort(key=lambda r: r["knownRansomwareCampaignUse"] != "Known")
        overdue = sum(r["dueDate"] < as_of for r in matches)
        print(f"  {watch['vendor']} / {watch['product']}: "
              f"{len(matches)} matches, {overdue} overdue")
        for row in matches:
            print(f"    {row['cveID']} added {row['dateAdded']} due {row['dueDate']} "
                  f"ransomware {row['knownRansomwareCampaignUse']}")

    since = (date.fromisoformat(as_of) - timedelta(days=30)).isoformat()
    last30 = [r for r in rows if r["dateAdded"] >= since]
    print(f"\nTask 2a - added on or after {since}: {len(last30)}")
    print("  known ransomware:",
          sum(r["knownRansomwareCampaignUse"] == "Known" for r in last30))
    for vendor, count in top_vendors(last30):
        print(f"  {vendor}: {count}")

    print(f"\nTask 2b - database rows: {len(rows)}")
    print("  known ransomware:",
          sum(r["knownRansomwareCampaignUse"] == "Known" for r in rows))
    for month, count in sorted(Counter(r["dateAdded"][:7] for r in rows).items()):
        print(f"  {month}: {count}")

    print("\nTask 2c - action list rows per vendor")
    for vendor, count in top_vendors(rows):
        print(f"  {vendor}: {count}")
    print("  total:", sum(count for _, count in top_vendors(rows)))


if __name__ == "__main__":
    main()
