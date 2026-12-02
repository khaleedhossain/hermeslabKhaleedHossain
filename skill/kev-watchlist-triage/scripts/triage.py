# INF601 - Advanced Programming in Python
# Khaleed Hossain
# Hermes Lab
import csv, sys

kev_path, watchlist_path, as_of_path, out_path = sys.argv[1:5]
as_of = open(as_of_path).read().strip()

with open(watchlist_path, newline="") as f:
    watchlist = list(csv.DictReader(f))
with open(kev_path, newline="") as f:
    kev = list(csv.DictReader(f))

matches = []
for w in watchlist:
    for row in kev:
        if row["vendorProject"].lower() == w["vendor"].lower() and \
           w["product"].lower() in row["product"].lower():
            matches.append(row)

matches.sort(key=lambda r: r["cveID"])
matches.sort(key=lambda r: r["dateAdded"], reverse=True)
matches.sort(key=lambda r: r["knownRansomwareCampaignUse"] != "Known")

overdue = sum(1 for r in matches if r["dueDate"] < as_of)
print(f"As of {as_of}: {len(matches)} matches, {overdue} overdue")

with open(out_path, "w") as f:
    f.write(f"# KEV watchlist triage (as of {as_of})\n\n")
    f.write(f"{len(matches)} matches, {overdue} overdue\n\n")
    f.write("| CVE | Vendor | Product | Added | Due | Ransomware | Overdue |\n")
    f.write("|---|---|---|---|---|---|---|\n")
    for r in matches:
        od = "yes" if r["dueDate"] < as_of else "no"
        f.write(f"| {r['cveID']} | {r['vendorProject']} | {r['product']} | "
                f"{r['dateAdded']} | {r['dueDate']} | "
                f"{r['knownRansomwareCampaignUse']} | {od} |\n")
