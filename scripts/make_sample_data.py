# INF601 - Advanced Programming in Python
# Khaleed Hossain
# Hermes Lab
"""Create the synthetic input files for the three Hermes automation tasks.

Everything is made up: the IP addresses come from the ranges reserved for
documentation, and the vulnerability IDs are SAMPLE-nnn, not real CVEs.
The random seed is fixed, so every run produces the same files.
"""
import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

TASKS = Path(__file__).resolve().parent.parent / "tasks"


def write_auth_log(rng):
    """Write an SSH-style log containing successful and failed logins."""
    ips = ["192.0.2.10", "192.0.2.44", "198.51.100.7", "198.51.100.23", "203.0.113.99"]
    users = ["root", "admin", "alice", "bob", "backup"]
    when = datetime(2026, 11, 1, 0, 0, 0)
    lines = []
    for number in range(300):
        when += timedelta(seconds=rng.randint(5, 600))
        ip = rng.choices(ips, weights=[30, 25, 10, 10, 25])[0]
        user = rng.choice(users)
        failed = rng.random() < (0.9 if ip == "203.0.113.99" else 0.3)
        result = "Failed" if failed else "Accepted"
        lines.append(
            f"{when:%b %d %H:%M:%S} lab sshd[{1000 + number}]: "
            f"{result} password for {user} from {ip} port {rng.randint(20000, 60000)} ssh2"
        )
    (TASKS / "task1_logs" / "auth.log").write_text("\n".join(lines) + "\n")


def write_vulnerabilities(rng):
    """Write a CSV of made-up vulnerabilities, including some messy values."""
    vendors = ["Acme", "Globex", "Initech", "Umbrella"]
    path = TASKS / "task2_vulns" / "vulnerabilities.csv"
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["id", "vendor", "cvss", "exploited", "date_added"])
        for number in range(1, 41):
            score = "" if number % 13 == 0 else round(rng.uniform(2.0, 10.0), 1)
            vendor = rng.choice(vendors)
            if number % 7 == 0:
                vendor = vendor.upper()
            writer.writerow([
                f"SAMPLE-{number:03d}", vendor, score,
                rng.choice(["yes", "no", "no"]),
                date(2026, 10, 1) + timedelta(days=rng.randint(0, 55)),
            ])


def write_messy_folder(rng):
    """Write badly named files for the agent to rename and sort."""
    kinds = {"scan": "txt", "notes": "md", "inventory": "csv"}
    for number in range(1, 13):
        kind = rng.choice(list(kinds))
        day = date(2026, 10, 1) + timedelta(days=rng.randint(0, 55))
        name = rng.choice(["Copy of ", "FINAL ", "new ", ""]) + f"{kind} {number}.{kinds[kind]}"
        (TASKS / "task3_files" / name).write_text(
            f"type: {kind}\ndate: {day}\nrecord: {number}\n"
        )


def main():
    """Create all the task folders and their files."""
    for folder in ("task1_logs", "task2_vulns", "task3_files"):
        (TASKS / folder).mkdir(parents=True, exist_ok=True)
    rng = random.Random(601)
    write_auth_log(rng)
    write_vulnerabilities(rng)
    write_messy_folder(rng)
    print(f"Sample data written to {TASKS}")


if __name__ == "__main__":
    main()
