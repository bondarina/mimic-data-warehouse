"""
Explore the raw MIMIC-IV patients dataset.

Purpose:
- Read the compressed CSV source file.
- Inspect column names.
- Count columns and records.
- Display the first five records.
- Inspect sample values and their Python data types.

The source data remains unchanged.
"""

from pathlib import Path
import csv
import gzip

# Define the path to the source file.
project_dir = Path("/Users/darina/Documents/ChatGPT/D. DE/mimic-data-warehouse")
# Alternative way (more advanced)
# project_dir = Path(__file__).resolve().parent.parent

file_path = (
    project_dir
    / "data"
    / "raw"
    / "mimic-iv-clinical-database-demo-2.2"
    / "hosp"
    / "patients.csv.gz"
)

# Read the compressed CSV without extracting it.
with gzip.open(file_path, mode="rt", encoding="utf-8", newline="") as file:
   reader = csv.DictReader(file)
   columns = reader.fieldnames
   rows = list(reader)

# Display dataset structure and record counts.
print("Column names:")
print(columns)

print("\nNumber of columns:", len(columns))
print("Number of records:", len(rows))

# Display the first five records.
print("\nFirst 5 records:")
for row in rows[:5]:
   print(row)

# Inspect sample values and their Python data types.
print("\nSample values and data types:")
for column in columns:
   value = rows[0][column]
   print(column, value, type(value))

# Check the first record for empty values.
print("\nEmpty values in the first record:")
for column in columns:
  value = rows[0][column]
  if value == "":
     print(f"{column} Empty value")

# Count empty dod values across all records.
empty_count = 0

for row in rows:
   # Check whether dod is an empty string.
   # If it is, increase empty_count by 1.
    if row["dod"] == "":
       empty_count += 1
    
print("Empty dod values:", empty_count)

# Just decorator
print("")
print("="*50)
print("")

# Count empty strings and whitespace-only values in each column.
for column in columns:
    empty_count = 0
    whitespace_count = 0

    for row in rows:
       # Check the value in the current column.
       # Increase the counter if it is an empty string.
       if row[column] == "":
          empty_count += 1
       elif row[column].strip() == "":     
          whitespace_count += 1

    print(f"In column {column} there are {empty_count} empty values")
    empty_percentage = empty_count / len(rows) * 100
    print(f"Percentage of empty values is: {empty_percentage}%")
    print(f"In column {column} there are {whitespace_count} whitespace values")