# Task 2b: build a database

Channel: Telegram (Hermes), with checks and the final fix over SSH. Assembled
from copied replies and terminal output. Requests are summarized. Claude Code
drafted the prompts.

Outputs: [kev.db](output/kev.db), [task2b.py](output/task2b.py),
[task2b_database.md](output/task2b_database.md)

## 1. Request: load the CSV into SQLite with cveID as primary key
Hermes replied (verbatim):

> The script encountered an error while loading the CSV into the database:
> Error loading CSV into database: You did not supply a value for binding
> parameter :vendorName.

> The script is still encountering an error due to the missing vendorName column
> in the CSV file. [...]

> Context length exceeded: max compression attempts (3) reached.

The column is actually `vendorProject`.

## 2. New conversation: rewrite with the exact column names
My check over SSH showed a new error and an empty database:

    Error loading CSV into database: Binding 1 has no name, but you supplied a dictionary (which has only names).
    Database row count: 0
    CSV row count: 201
    Count where knownRansomwareCampaignUse is Known: 0

## 3. New conversation: pass a tuple and add the course header
The script was unchanged: line 35 still passed `reader` to `executemany`.
`hermes` was not available as a terminal command.

## 4. Fix applied by me over SSH, using a command from Claude Code

    cd /opt/data/lab/output && sed -i "s/''', reader)/''', (tuple(r.values()) for r in reader))/" task2b.py && sed -i '1a # INF601 - Advanced Programming in Python\n# Khaleed Hossain\n# Hermes Lab' task2b.py && python3 task2b.py && cat task2b_database.md

    Database row count: 201
    CSV row count: 201
    Count where knownRansomwareCampaignUse is Known: 10
    Count per month of dateAdded:
    2026-06: 23
    2026-07: 26
    2026-08: 31
    2026-09: 43
    2026-10: 36
    2026-11: 42

    $ python3 -c "import sqlite3; print(sqlite3.connect('kev.db').execute(\"select count(*), sum(knownRansomwareCampaignUse='Known') from kev\").fetchone())"
    (201, 10)

## Result
Counts match `scripts/expected_results.py`. Hermes wrote most of the script, but
the line that made the load work was not its fix.
