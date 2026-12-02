#!/usr/bin/env python3
# INF601 - Advanced Programming in Python
# Khaleed Hossain
# Hermes Lab

import csv
from datetime import datetime, timedelta
import os

# Read the date from the file
with open('/opt/data/lab/tasks/as_of.txt', 'r') as f:
    as_of_date_str = f.read().strip()
as_of_date = datetime.strptime(as_of_date_str, '%Y-%m-%d')
start_date = as_of_date - timedelta(days=30)

# Read the CSV and filter rows based on dateAdded
filtered_rows = []
with open('/opt/data/lab/tasks/kev_recent.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        date_added = datetime.strptime(row['dateAdded'], '%Y-%m-%d')
        if date_added >= start_date:
            filtered_rows.append(row)

# Calculate totals and counts
known_count = sum(1 for row in filtered_rows if row['knownRansomwareCampaignUse'] == 'Known')
total_count = len(filtered_rows)

# Get top five vendorProject values by count, ties in name order
vendor_projects = [(row['vendorProject'], row['dateAdded']) for row in filtered_rows]
vendor_project_counts = {}
for vp, _ in vendor_projects:
    vendor_project_counts[vp] = vendor_project_counts.get(vp, 0) + 1
sorted_vendor_projects = sorted(vendor_project_counts.items(), key=lambda x: (-x[1], x[0]))[:5]

# Print the results
print(f'Total records: {total_count}')
print(f'Records with knownRansomwareCampaignUse as Known: {known_count}')
print('Top five vendorProject values by count (ties in name order):')
for project, count in sorted_vendor_projects:
    print(f'{project}: {count}')

# Write the results to a file
with open('/opt/data/lab/output/task2a_alerts.md', 'w') as alerts_file:
    alerts_file.write(f'# Task 2a Alerts Report\n\nTotal records: {total_count}\n\nRecords with knownRansomwareCampaignUse as Known: {known_count}\n\nTop five vendorProject values by count:\n\n1. {sorted_vendor_projects[0][0]}: {sorted_vendor_projects[0][1]}\n2. {sorted_vendor_projects[1][0]}: {sorted_vendor_projects[1][1]}\n3. {sorted_vendor_projects[2][0]}: {sorted_vendor_projects[2][1]}\n4. {sorted_vendor_projects[3][0]}: {sorted_vendor_projects[3][1]}\n5. {sorted_vendor_projects[4][0]}: {sorted_vendor_projects[4][1]}' if sorted_vendor_projects else '')