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

The three Week 15 automation tasks are defined in [PROMPTS.md](PROMPTS.md).
Their transcripts and output files are not yet in this repository.

| Task | Goal | Transcript |
| --- | --- | --- |
| 2a | Report on KEV entries added in the last 30 days | Not yet added |
| 2b | Load the KEV snapshot into a SQLite database and verify counts | Not yet added |
| 2c | Per-vendor remediation checklists, created after my approval | Not yet added |

## The skill

[kev-watchlist-triage](skill/kev-watchlist-triage/SKILL.md) matches the CISA KEV
snapshot against the dashboard watchlist, ranks the matches (known ransomware
use, then newest, then CVE ID), marks overdue entries and saves a Markdown
report.

- [Skill creation](runs/skill_creation.md): the first `SKILL.md` was written as
  one line containing literal `\n` characters.
- [Skill use](runs/skill_use.md): the first run wrongly reported no matches.
- [Report](runs/output_skill_check.md): after the fix, 10 matches, all overdue.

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

## Hermes vs. Claude Code

TODO: What felt similar (loop, tools, permissions) and what differed (persistent
memory, Telegram, a server I don't control).

## Connection to my final project

My Week 13 outline proposed a Flask Cybersecurity Vulnerability Dashboard using
CISA KEV or NVD data, with a small MCP server that searches vulnerabilities by
product and summarizes recent alerts.

TODO: Confirm or revise that choice, using what I saw in this lab, and say why.

## AI Usage

Claude Code created the repository structure, the data export and answer checker
scripts, the setup checklist, the starting prompts and the README template. It
also drafted the skill and review sections of this README from my transcripts
and added the course header to `triage.py`.

Hermes attempted to build and run the skill. Its mistakes and the manual fixes
are described above and in `runs/`.
