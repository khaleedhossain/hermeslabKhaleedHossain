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

TODO: For each of the three tasks, give the goal, the result and a link to the transcript.

## The skill

TODO: What it does, where I used it and how I refined it.

## How I directed the agent

TODO: My goal, the tool calls, my review, what went wrong and how I fixed it.

## Hermes vs. Claude Code

TODO: What felt similar (loop, tools, permissions) and what differed (persistent
memory, Telegram, a server I don't control).

## Connection to my final project

My Week 13 outline proposed a Flask Cybersecurity Vulnerability Dashboard using
CISA KEV or NVD data, with a small MCP server that searches vulnerabilities by
product and summarizes recent alerts.

TODO: Confirm or revise that choice, using what I saw in this lab, and say why.

## AI Usage

Claude Code created the repository structure, the data export and answer
checker scripts, the setup checklist, the starting prompts and this README template.

TODO: What Hermes did, and what I decided, prompted and corrected.
