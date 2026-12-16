
import csv
from pathlib import Path
from collections import Counter

# Project folder
project_folder = Path(__file__).resolve().parent.parent

# Working copy
input_file = project_folder / "output" / "practice-data-working.csv"

# Test 1: Normal Input
print("T01 - Normal Input")

if input_file.exists():
    with open(input_file, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    if len(rows) > 0:
        print("Observed: Valid input received")
        print("Result: PASS")
    else:
        print("Observed: Input file is empty")
        print("Result: FAIL")
else:
    print("Observed: Input file not found")
    print("Result: FAIL")


# Test 2: Missing Input
print("\nT02 - Missing Input")

missing_file = project_folder / "output" / "missing-file.csv"

if missing_file.exists():
    print("Observed: File exists")
    print("Result: FAIL")
else:
    print("Observed: Missing input detected")
    print("Result: PASS")


# Test 3: Constraint Violation
print("\nT03 - Constraint Violation")

if input_file.exists():
    with open(input_file, "r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    # Create a duplicate event_id in test data only
    if rows:
        test_rows = [row.copy() for row in rows]
        test_rows.append(test_rows[0].copy())

        event_ids = [row["event_id"] for row in test_rows]
        duplicates = [
            key for key, count in Counter(event_ids).items()
            if count > 1
        ]

        if duplicates:
            print("Observed: Duplicate event_id detected")
            print("Result: PASS")
        else:
            print("Observed: No duplicate detected")
            print("Result: FAIL")
else:
    print("Observed: Input file not found")
    print("Result: FAIL")

print("\nValidation testing completed!")
