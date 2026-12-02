# INF601 - Advanced Programming in Python
# Khaleed Hossain
# Hermes Lab
import csv, os
from collections import Counter

OUT = "/opt/data/lab/output/task2c_actions"
rows = list(csv.DictReader(open("/opt/data/lab/tasks/kev_recent.csv", newline="")))
counts = Counter(r["vendorProject"] for r in rows)
top = sorted(counts, key=lambda v: (-counts[v], v))[:5]
os.makedirs(OUT, exist_ok=True)
manifest = ["# Manifest", ""]
for vendor in top:
    items = sorted((r for r in rows if r["vendorProject"] == vendor),
                   key=lambda r: (r["dueDate"], r["cveID"]))
    name = vendor.replace(" ", "_").replace("/", "_") + ".md"
    with open(os.path.join(OUT, name), "w") as f:
        f.write("# " + vendor + " remediation checklist\n\n")
        for r in items:
            f.write("- [ ] " + " | ".join([r["cveID"], r["product"], "due " + r["dueDate"]]) + "\n")
    manifest.append("- " + name + ": " + str(len(items)) + " rows")
manifest.append("- Total: " + str(sum(counts[v] for v in top)) + " rows")
text = "\n".join(manifest) + "\n"
open(os.path.join(OUT, "manifest.md"), "w").write(text)
print(text)
