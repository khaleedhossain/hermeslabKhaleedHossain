#!/usr/bin/env python3
# INF601 - Advanced Programming in Python
# Khaleed Hossain
# Hermes Lab
import csv
import sqlite3

# Connect to the SQLite database
conn = sqlite3.connect('/opt/data/lab/output/kev.db')
cur = conn.cursor()

# Drop table if it exists
try:
    cur.execute("DROP TABLE IF EXISTS kev")
except Exception as e:
    print(f'Error dropping table: {e}')

# Create table if it doesn't exist
try:
    cur.execute('''CREATE TABLE kev (
        cveID TEXT PRIMARY KEY,
        vendorProject TEXT,
        product TEXT,
        dateAdded TEXT,
        dueDate TEXT,
        knownRansomwareCampaignUse TEXT,
        shortDescription TEXT
    )''')
except Exception as e:
    print(f'Error creating table: {e}')

# Load CSV into the database
try:
    with open('/opt/data/lab/tasks/kev_recent.csv', 'r') as f:
        reader = csv.DictReader(f)
        cur.executemany('''INSERT OR IGNORE INTO kev (
            cveID, vendorProject, product, dateAdded, dueDate, knownRansomwareCampaignUse, shortDescription
        ) VALUES (?, ?, ?, ?, ?, ?, ?)''', (tuple(r.values()) for r in reader))
except Exception as e:
    print(f'Error loading CSV into database: {e}')

# Commit changes and close connection
conn.commit()
conn.close()

# Count rows in the database
conn = sqlite3.connect('/opt/data/lab/output/kev.db')
cur = conn.cursor()
db_row_count = cur.execute('SELECT COUNT(*) FROM kev').fetchone()[0]
conn.close()

# Count rows in the CSV
with open('/opt/data/lab/tasks/kev_recent.csv', 'r') as f:
    csv_reader = csv.reader(f)
    csv_row_count = sum(1 for row in csv_reader) - 1  # Subtract header row

# Count rows where knownRansomwareCampaignUse is 'Known'
conn = sqlite3.connect('/opt/data/lab/output/kev.db')
cur = conn.cursor()
known_ransomware_count = cur.execute('SELECT COUNT(*) FROM kev WHERE knownRansomwareCampaignUse = ?', ('Known',)).fetchone()[0]
conn.close()

# Count per month of dateAdded
conn = sqlite3.connect('/opt/data/lab/output/kev.db')
cur = conn.cursor()
cur.execute('''CREATE TEMPORARY TABLE temp_month_counts AS
    SELECT strftime('%Y-%m', dateAdded) AS month, COUNT(*) AS count
    FROM kev
    GROUP BY month''')
monthly_counts = cur.execute('SELECT month, count FROM temp_month_counts ORDER BY month ASC').fetchall()
conn.close()

# Print results
print(f'Database row count: {db_row_count}')
print(f'CSV row count: {csv_row_count}')
print(f'Count where knownRansomwareCampaignUse is Known: {known_ransomware_count}')
print('Count per month of dateAdded:')
for month, count in monthly_counts:
    print(f'{month}: {count}')

# Save results to file
with open('/opt/data/lab/output/task2b_database.md', 'w') as f:
    f.write('# INF601 - Advanced Programming in Python\n')
    f.write('Khaleed Hossain\n')
    f.write('Hermes Lab\n')
    f.write(f'Database row count: {db_row_count}\n')
    f.write(f'CSV row count: {csv_row_count}\n')
    f.write(f'Count where knownRansomwareCampaignUse is Known: {known_ransomware_count}\n')
    f.write('Count per month of dateAdded:\n')
    for month, count in monthly_counts:
        f.write(f'{month}: {count}\n')