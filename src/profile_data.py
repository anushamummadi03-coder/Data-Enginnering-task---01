
import csv
from pathlib import Path

# Get the project folder
project_folder = Path(__file__).resolve().parent.parent

# CSV file location
file_path = project_folder / "data" / "practice-data.csv"

# Read the CSV file
with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    # Display column names
    print("Column Names:")
    print(reader.fieldnames)

    # Read all records
    rows = list(reader)

    print("\nTotal Records:", len(rows))

    # Display first 5 records
    print("\nFirst 5 Records:")
    for row in rows[:5]:
        print(row)
    print("Profile Data Script Started")
