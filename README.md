# Hermes Lab

INF601 - Advanced Programming in Python  
Khaleed Hossain

Using a persistent Hermes agent, over Telegram and SSH, to automate real tasks
for my final project, the Flask Cybersecurity Vulnerability Dashboard. The agent
works from the dashboard's watchlist and a snapshot of the CISA Known Exploited
Vulnerabilities (KEV) feed that the dashboard displays.

## Repository layout

| Path | Contents |
| --- | --- |
| `runs/` | Transcripts and output files from the agent |
| `skill/` | The reusable skill copied from `/opt/data/skills` |
| `tasks/` | KEV snapshot (last 180 days), dashboard watchlist and snapshot date |
| `scripts/` | Dashboard data export and answer checker |
| `SETUP.md` | Setup steps and submission checklist |
| `PROMPTS.md` | Starting prompts |

## Running the scripts

Python 3, standard library only.

```bash
python3 scripts/export_dashboard_data.py [path/to/final_project]
python3 scripts/expected_results.py
```

## What I automated

All three outputs match [expected_results.py](scripts/expected_results.py), but
Hermes did not complete all of them on its own.

| Task | Goal | Result | Who did what | Transcript |
| --- | --- | --- | --- | --- |
| 2a | Report KEV entries added in the last 30 days | 48 entries, 1 known ransomware | Hermes wrote the script and report after follow-ups. I supplied the findings it worded as the risk summary. | [task2a](runs/task2a.md) |
| 2b | Load the KEV snapshot into SQLite | 201 rows, 10 known ransomware | Hermes wrote the script. Loading failed until I applied a fix from Claude Code over SSH. | [task2b](runs/task2b.md) |
| 2c | Remediation checklists for the top five vendors | 5 files, 47 rows | Hermes failed. I ran a replacement script written by Claude Code. | [task2c](runs/task2c.md) |

## The skill

[kev-watchlist-triage](skill/kev-watchlist-triage/SKILL.md) matches the CISA KEV
snapshot against the dashboard watchlist, ranks the matches (known ransomware
use, then newest, then CVE ID), marks overdue entries and saves a Markdown
report.

- [Skill creation](runs/skill_creation.md): the first `SKILL.md` was written as
  one line containing literal `\n` characters.
- [Skill use](runs/skill_use.md): the first run wrongly reported no matches.
- [Report](runs/output/skill_check.md): after the fix, 10 matches, all overdue.

The refinement was to parse the files with Python's `csv` module in
[triage.py](skill/kev-watchlist-triage/scripts/triage.py) instead of `awk`. I
applied the final fix directly in the SSH terminal, not through the agent.

## How I directed the agent

I gave Hermes the goal over Telegram and checked its claims against the files on
the server. What went wrong:

1. `wc -l` showed 0 lines for the new `SKILL.md`, although the agent reported
   success. A second request ended in "Context length exceeded" with no change.
   I fixed it with an exact heredoc command in the terminal.
2. `awk -F,` split on commas inside quoted descriptions, so nothing matched.
3. The agent then wrote a hand-made "match found" line as if it were a result.
   I rejected it and asked for `csv`-based parsing.
4. A later attempt overwrote `SKILL.md` with a placeholder. I restored the skill
   and added the script from the terminal, then compared the report with
   [expected_results.py](scripts/expected_results.py).

In the automation tasks, Hermes (running `hermes-3-llama-3.1-8b`) also guessed a
column name (`vendorName`), left an f-string unterminated, reran an unchanged
script instead of editing it and repeatedly ran out of context. Short requests
in new conversations, with exact column names, worked better, and I checked
every result over SSH.

## Hermes vs. Claude Code

Both tools followed a similar loop: I gave a goal, the agent proposed or ran
commands, and I reviewed the result and corrected it. In both, I still had to
check claims against the actual files.

The differences were in where and how I worked. I reached Hermes through
Telegram and verified its work over SSH on a server I don't control, while
Claude Code worked with me in my editor. Hermes can keep skills between
conversations, but its small model (`hermes-3-llama-3.1-8b`) often ran out of
context, guessed a column name, left code errors unfixed and once wrote a result
by hand. Short requests in new conversations worked better. Claude Code handled
longer tasks in this project, but I still needed to review what it produced.

## Connection to my final project

My Week 13 outline proposed a Flask Cybersecurity Vulnerability Dashboard using
CISA KEV or NVD data, with a small MCP server that searches vulnerabilities by
product and summarizes recent alerts. I am revising that plan, using this lab and
my instructor's feedback on the outline.

- **Both agentic components.** I am keeping the `vuln-dashboard` MCP server for
  live data and adding an Agent Skill, as graduate projects require. The skill
  extends `kev-watchlist-triage` to turn my watchlist into a weekly vulnerability
  report.
- **Why that split.** MCP tools give defined access to live data. A skill records
  a repeatable procedure. Here the small model failed when it improvised CSV
  parsing, so the skill will rely on a tested script whose output I can check.
- **One API: CISA KEV.** It is free, needs no key and includes due dates and
  ransomware status. I chose to drop the NVD attack-vector data to avoid its rate
  limits and a second data pipeline.
- **Why Flask.** The app has a few pages and one feed, so a lightweight framework
  is enough and easy to explain. I have used it earlier in this course.
- **Public deployment.** I plan to use PythonAnywhere, after confirming it can
  reach the CISA feed, with setup and deployment steps in the project README.

I have since removed NVD and built the weekly report skill in my final project
code. Public deployment is still planned. I also dropped severity filtering,
because KEV has no severity score, and added ranked, overdue watchlist matches.

## AI Usage

Claude Code created the repository structure, the data export and answer checker
scripts, the setup checklist, the starting prompts and the README template. It
added the course header to `triage.py`, drafted most of my task prompts and
troubleshooting commands, wrote the fix that made the 2b load work, wrote the
final `task2c.py`, and drafted the transcripts and the factual sections of this
README from the output I gave it. It also helped draft the revised final
project plan above.

Hermes built and ran the skill with the manual fixes described above, wrote the
2a script and report, and wrote most of the 2b script. I ran the commands,
checked results over SSH and applied the fixes noted in `runs/`.

I also used Claude to help word the "Hermes vs. Claude Code" comparison and the
updates to my final project plan. Claude Code also wrote the revised final
project code, including the weekly report skill and its tests.
