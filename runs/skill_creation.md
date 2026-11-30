# Skill creation — kev-watchlist-triage

Channel: Telegram (khaleed_hermes_bot). Reconstructed from my prompts and the
agent's reported results; replies are summarized where I did not copy the
literal bot text, and noted as such below.

## Turn 1 — initial build prompt

**Me:**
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

**Agent (summarized):** reported that it created
`/opt/data/skills/kev-watchlist-triage/SKILL.md` and showed its content.

**Problem found on inspection (`ls` + `cat` on the server):** the file was a
single physical line — `wc -l` reported 0. The agent had written the literal
two characters `\` and `n` everywhere a real line break belonged, instead of
actual newlines. The frontmatter (`---` / `name:` / `description:` / `---`)
was present as text but not as separate lines, so it would not parse as valid
skill frontmatter.

## Turn 2 — first fix attempt (failed)

**Me:**
> The SKILL.md file has literal backslash-n characters instead of real line
> breaks — run `wc -l ...` to confirm it shows 0. Rewrite the file so it has
> real newlines ... Verify afterward that `wc -l` reports more than 1 line,
> then show me the file.

**Agent:** replied that it was done, then sent:
> "Context length exceeded: max compression attempts (3) reached."

**Check on the server:** `wc -l` still reported **0** — nothing had actually
changed. The conversation had exhausted its context and could not reliably
act anymore.

## Turn 3 — fix via an explicit heredoc command (succeeded)

Rather than ask the (now-unreliable) conversation to improvise another fix, I
gave it one exact shell command to run verbatim, with no room to reinterpret
it:

```
cat > /opt/data/skills/kev-watchlist-triage/SKILL.md <<'EOF'
---
name: kev-watchlist-triage
description: Triage CISA known exploited vulnerabilities against a watchlist
---
Given a CSV of CISA known exploited vulnerabilities, a watchlist CSV (with
columns vendor and product), and an "as of" date:
...
EOF
```

**Result, verified directly on the server:**
```
$ wc -l /opt/data/skills/kev-watchlist-triage/SKILL.md
14 /opt/data/skills/kev-watchlist-triage/SKILL.md

$ cat /opt/data/skills/kev-watchlist-triage/SKILL.md
---
name: kev-watchlist-triage
description: Triage CISA known exploited vulnerabilities against a watchlist
---
Given a CSV of CISA known exploited vulnerabilities, a watchlist CSV (with
columns vendor and product), and an 'as of' date:

1. Filter the CISA CSV for rows where the vendor matches exactly and the
   product contains the watched product, ignoring case.
2. Rank the filtered rows: known ransomware use first, then newest
   dateAdded, then cveID.
3. Mark rows whose dueDate is before the 'as of' date as overdue.
4. Save a short Markdown report of the findings.
5. Verify the counts with terminal commands before reporting them.
```

14 real lines, valid frontmatter. This fix was typed directly at the SSH
terminal prompt rather than asked of the chat agent, because the Telegram
conversation had already proven unreliable twice in a row (the literal `\n`
bug, then a "done" claim with no actual change). The skill's *content* and
*requirements* are still entirely the agent's work from Turn 1 — only the
mechanical act of re-saving it with real newlines was done by hand, as a
workaround for the conversation's context limit.

## Note for the write-up

This is the "went off track → corrected" evidence: a structural bug in the
agent's file output (escaped newlines), caught by checking `wc -l` rather
than trusting the agent's own "looks right" claim, and a context-limit
failure that required switching from chat-driven fixes to a direct,
unambiguous terminal command.
