---
name: kev-watchlist-triage
description: Triage CISA known exploited vulnerabilities against a watchlist
---
Given a CSV of CISA known exploited vulnerabilities, a watchlist CSV (with
columns vendor and product), and an "as of" date:

1. Filter the CISA CSV for rows where vendorProject matches the watchlist
   vendor exactly and product contains the watchlist product, ignoring case.
2. Rank matches: known ransomware use first, then newest dateAdded, then
   cveID.
3. Mark rows whose dueDate is before the "as of" date as overdue.
4. Use scripts/triage.py (csv module, not awk) to compute this and save a
   Markdown report. Verify counts before reporting them.
