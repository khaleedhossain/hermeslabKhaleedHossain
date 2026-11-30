# Starting prompts

These are first drafts. Check each result, send corrections in your own words,
and keep the whole exchange in the transcript. All tasks use data from the
Cybersecurity Vulnerability Dashboard (my final project).

## Week 14: build the skill (assignment Task 3)

> Create a skill called kev-watchlist-triage under /opt/data/skills. SKILL.md
> must start with a line `---`, then `name: kev-watchlist-triage`, then
> `description: <one line>`, then a closing `---`, followed by instructions.
> The instructions: given a CSV of CISA known exploited vulnerabilities, a
> watchlist CSV (vendor, product) and an "as of" date, find the rows where the
> vendor matches exactly and the product contains the watched product, ignoring
> case. Rank known ransomware use first, then newest dateAdded, then cveID.
> Mark rows whose dueDate is before the "as of" date as overdue. Save a short
> Markdown report and verify the counts with terminal commands. Then show me
> the file.

Check with `ls /opt/data/skills/`.

## Week 14: use the skill

Start a **new** conversation:

> Use your kev-watchlist-triage skill on ~/lab/tasks/kev_recent.csv and
> ~/lab/tasks/watchlist.csv, using the date in ~/lab/tasks/as_of.txt. Save the
> report to ~/lab/output/skill_check.md.

Check: matches, order and overdue count match `python3 scripts/expected_results.py`.
If something is wrong or unclear, tell the agent to fix the skill, then run it
again in another new conversation.

## Week 15: automation tasks (assignment Task 2)

## Task 2a: recent alerts report

> Using ~/lab/tasks/kev_recent.csv, report on vulnerabilities added in the 30
> days up to the date in ~/lab/tasks/as_of.txt, including that first day. Give
> the total, the number with known ransomware use, the top five vendors (ties
> in name order) and a short plain-language summary of the main risks. Save it
> to ~/lab/output/task2a_alerts.md.

Check: totals and vendors match the expected results.

## Task 2b: build a database

> Load ~/lab/tasks/kev_recent.csv into a SQLite database at
> ~/lab/output/kev.db using a script you save beside it. Choose a sensible
> schema with cveID as the primary key. Query it for the row count, the known
> ransomware count and the count per month added, verify the row count against
> the CSV, and save the results to ~/lab/output/task2b_database.md.

Check: counts match the expected results.

## Task 2c: remediation action lists

> From ~/lab/tasks/kev_recent.csv, propose a plan for one Markdown checklist per
> vendor for the five vendors with the most entries (ties in name order), sorted
> by due date. Wait for my approval. Then create them in
> ~/lab/output/task2c_actions/ with a manifest of files and row counts, verify
> the totals, and leave the input file unchanged.

Check: five lists, and row counts match the expected results.
