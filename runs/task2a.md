# Task 2a: recent alerts report

Channel: Telegram (Hermes), with checks over SSH. Assembled from copied replies
and terminal output. My exact Telegram messages were mostly not copied, so each
request below is a summary. Claude Code drafted the prompts.

Outputs: [task2a_alerts.md](output/task2a_alerts.md), [task2a.py](output/task2a.py)

## 1. Request: write a csv-module script for the 30-day window
Hermes wrote `task2a.py` and showed the code, but did not show a run.

My check over SSH:

    $ ls -l task2a.py; wc -l task2a.py; python3 task2a.py
    -rw------- 1 hermes hermes 1585 Dec  2 20:38 task2a.py
    40 task2a.py
    Total records: 48
    Records with knownRansomwareCampaignUse as Known: 1
    Top five vendorProject values by count (ties in name order):
    Mitel
    Cisco
    Danfoss
    Apache
    Barracuda Networks

The vendor counts were missing and there was no report file.

## 2. Request: print the counts and save the report
Hermes reran the old script and replied:

> There is no file named task2a_alerts.md in the specified location
> /opt/data/lab/output/. Therefore, the cat command failed to read the file.

## 3. Correction: edit the script, do not just rerun it
Hermes updated the script and reported 48 records, 1 known ransomware, and
Mitel 5, Cisco 3, Danfoss 3, Apache 2, Barracuda Networks 2.

## 4. Request: add a plain-language risk summary
The first attempts did not add the section to the file. I ran this over SSH to
get a sample of 10 rows:

    python3 -c "import csv; r=[x for x in csv.DictReader(open('/opt/data/lab/tasks/kev_recent.csv', newline='')) if x['dateAdded']>='2026-10-28']; [print(x['vendorProject'],'|',x['product'],'|',x['shortDescription'][:200]) for x in r[:10]]"

It showed Drupal Core (1), OSGeo GeoServer (2), Vates Xen Orchestra (1),
Mitel MiCollab (5) and HPE Juniper Session Smart Router (1).

I then gave Hermes those findings in the prompt. It worded them as sentences and
appended the "Main risks" section, which I confirmed with `cat`.

## Result
Counts and vendors match `scripts/expected_results.py`. The summary covers only
a sample of 10 entries, and its findings came from my prompt.
