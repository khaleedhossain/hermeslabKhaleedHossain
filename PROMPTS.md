# Starting prompts

These are first drafts. Check each result, send corrections in your own words,
and keep the whole exchange in the transcript.

## Week 14: build the skill (assignment Task 3)

> Create a skill called auth-log-triage under /opt/data/skills. SKILL.md must
> start with a line `---`, then `name: auth-log-triage`, then
> `description: <one line>`, then a closing `---`, followed by instructions.
> The instructions: given an SSH auth log, count failed logins by IP and by
> user, flag any IP with an unusually high failure rate, and save a short
> Markdown report. Verify the counts with terminal commands. Then show me the file.

Check with `ls /opt/data/skills/`.

## Week 14: use the skill

Start a **new** conversation:

> Use your auth-log-triage skill on ~/lab/tasks/task1_logs/auth.log and save the
> report to ~/lab/output/skill_check.md.

Check: counts and failure rates match `python3 scripts/expected_results.py`.
If something is wrong or unclear, tell the agent to fix the skill, then run it
again in another new conversation.

## Week 15: automation tasks (assignment Task 2)

## Task 2a: log report

> Use your auth-log-triage skill on ~/lab/tasks/task1_logs/auth.log and save the
> report to ~/lab/output/task1_report.md.

Check: counts match `python3 scripts/expected_results.py`.

## Task 2b: vulnerability priorities

> Read ~/lab/tasks/task2_vulns/vulnerabilities.csv. Clean up inconsistent vendor
> names, list rows with missing scores separately, and rank the exploited
> vulnerabilities with CVSS 7.0 or higher. Save the cleaned CSV and a short
> report in ~/lab/output/. Do not change the original file.

Check: the ranked list and missing-score IDs match the expected results.

## Task 2c: organize files

> Look at the files in ~/lab/tasks/task3_files. Propose a plan that copies them
> into ~/lab/output/task3_sorted/<type>/ named <date>_<type>_<record>.<ext>,
> using the type and date inside each file. Wait for my approval, then do it,
> write a manifest of old and new names, and verify that no file was lost.

Check: 12 files in the result, counts per type match, originals untouched.
