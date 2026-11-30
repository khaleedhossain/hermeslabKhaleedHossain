# Hermes Lab: setup and evidence checklist

Replace `<server>` and `<port>` with the values from your instructor.
The Student Guide takes priority if it differs from these steps.

## 1. Week 14: bring the agent online (assignment Task 1)
1. `ssh hermes@<server> -p <port>`
2. In Telegram, create a bot with @BotFather and get your ID from @userinfobot.
3. In the container, add to `/opt/data/.env`:

       TELEGRAM_BOT_TOKEN=...
       TELEGRAM_ALLOWED_USERS=...

4. Send your bot a message and confirm it replies.

Never put the token in this repo, a screenshot or a chat.
If it leaks, send `/revoke` to @BotFather and update `/opt/data/.env`.

Log in with the password or SSH key your instructor set up. If SSH reports
"Host key changed" after a container rebuild, run
`ssh-keygen -R "[<server>]:<port>"` and reconnect.

## 2. Export the dashboard data and copy it to the agent
Add any other vendors and products you care about to the dashboard watchlist,
then run from this folder on your computer:

    python3 scripts/export_dashboard_data.py

Commit the updated `tasks/` files, then copy them to the agent:

    ssh -p <port> hermes@<server> 'mkdir -p ~/lab'
    scp -P <port> -r tasks hermes@<server>:~/lab/

## 3. Build the skill, then run the tasks
Follow [PROMPTS.md](PROMPTS.md). Week 14 is the skill only (assignment Task 3).
The automation tasks (Task 2) and the write-up (Task 4) are Week 15.
Save each transcript as soon as the run ends.

## 4. Copy the results back

    scp -P <port> -r hermes@<server>:/opt/data/skills/<your-skill-path> skill/
    scp -P <port> -r hermes@<server>:~/lab/output runs/

## 5. Done for Week 14
- [ ] Bot replies in Telegram
- [ ] Skill in `skill/`
- [ ] `runs/skill_creation.md` and `runs/skill_use.md` (a new conversation)
- [ ] `runs/output/skill_check.md` matches the checker
- [ ] No token or password in any file

## 6. Before submitting (end of Week 15)
- [ ] Three task transcripts and their output files in `runs/`
- [ ] At least one correction or refinement visible in the transcripts
- [ ] No TODO left in `README.md`
- [ ] No token or password in any file
- [ ] At least 5 meaningful commits
- [ ] GitHub repo named `hermeslabKhaleedHossain`
