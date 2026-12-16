
import shutil
from pathlib import Path

# Project folder
project_folder = Path(__file__).resolve().parent.parent

# Original CSV file
source_file = project_folder / "data" / "practice-data.csv"

# Working copy destination
output_file = project_folder / "output" / "practice-data-working.csv"

# Copy original data
shutil.copy2(source_file, output_file)

print("Working copy created successfully!")
print("Saved at:", output_file)
