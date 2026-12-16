
import csv
from pathlib import Path
from collections import Counter
from datetime import datetime

# Project folder
project_folder = Path(__file__).resolve().parent.parent

# Working copy location
file_path = project_folder / "output" / "practice-data-working.csv"

# Read CSV file
with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print("DATA QUALITY PROFILE")
print("--------------------")

# Total records
print("Total Records:", len(rows))

# Check duplicate event_id
event_ids = [row["event_id"] for row in rows]
duplicate_events = [
    key for key, count in Counter(event_ids).items() if count > 1
]

print("\nDuplicate event_id:", duplicate_events)

# Check duplicate order_id
order_ids = [row["order_id"] for row in rows]
duplicate_orders = [
    key for key, count in Counter(order_ids).items() if count > 1
]

print("Duplicate order_id:", duplicate_orders)

# Check updated_at format
invalid_timestamps = []

for row in rows:
    try:
        datetime.strptime(row["updated_at"], "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        invalid_timestamps.append(row["updated_at"])

print("Invalid timestamps:", invalid_timestamps)

print("\nProfiling completed!")
