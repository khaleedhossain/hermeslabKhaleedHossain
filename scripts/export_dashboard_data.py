# INF601 - Advanced Programming in Python
# Khaleed Hossain
# Hermes Lab
"""Export the final project dashboard's data for the Hermes agent.

Downloads the CISA KEV feed the dashboard uses and reads the watchlist from the
dashboard's database. Only vendor and product are read from the database, so no
usernames or password hashes leave your computer.
"""
import csv
import json
import sqlite3
import ssl
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.request import urlopen

LAB = Path(__file__).resolve().parent.parent
DASHBOARD = LAB.parent / "MiniProjectKhaleed_7" / "final_project"
FEED_URL = ("https://www.cisa.gov/sites/default/files/feeds/"
            "known_exploited_vulnerabilities.json")
DAYS = 180
FIELDS = ["cveID", "vendorProject", "product", "dateAdded", "dueDate",
          "knownRansomwareCampaignUse", "shortDescription"]


def write_csv(path, fields, rows):
    """Write rows to a CSV file with a header line."""
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        writer.writerows(rows)
    print(f"{len(rows)} rows written to {path.relative_to(LAB)}")


def read_watchlist(database):
    """Return the distinct vendor and product pairs saved in the dashboard."""
    connection = sqlite3.connect(f"{database.as_uri()}?mode=ro", uri=True)
    try:
        return connection.execute(
            "SELECT DISTINCT vendor, product FROM watch_item ORDER BY 1, 2"
        ).fetchall()
    finally:
        connection.close()


def https_context():
    """Return a verifying TLS context that also trusts the system CA bundle.

    The python.org installer on macOS may not find any certificates by itself.
    """
    context = ssl.create_default_context()
    bundle = Path("/etc/ssl/cert.pem")
    if bundle.is_file():
        context.load_verify_locations(cafile=bundle)
    return context


def main():
    """Export recent KEV entries and the watchlist into tasks/."""
    dashboard = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DASHBOARD
    database = dashboard / "app.db"
    if not database.is_file():
        sys.exit(f"No dashboard database at {database}")
    watchlist = read_watchlist(database)

    with urlopen(FEED_URL, timeout=60, context=https_context()) as response:
        feed = json.load(response)
    released = date.fromisoformat(feed["dateReleased"][:10])
    since = (released - timedelta(days=DAYS)).isoformat()
    recent = sorted(
        (item for item in feed["vulnerabilities"] if item["dateAdded"] >= since),
        key=lambda item: (item["dateAdded"], item["cveID"]),
        reverse=True,
    )

    tasks = LAB / "tasks"
    tasks.mkdir(exist_ok=True)
    write_csv(tasks / "kev_recent.csv", FIELDS,
              [[item.get(field, "") for field in FIELDS] for item in recent])
    write_csv(tasks / "watchlist.csv", ["vendor", "product"], watchlist)
    (tasks / "as_of.txt").write_text(f"{released}\n")
    print(f"Catalog release date: {released}")


if __name__ == "__main__":
    main()
