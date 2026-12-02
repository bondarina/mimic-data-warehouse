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
from datetime import datetime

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

# Check patient id uniqueness.
subject_ids = []

for row in rows:
   # Append the patient identifier to subject_ids.
   subject_ids.append(row["subject_id"])

unique_subject_ids = set(subject_ids)   

print("Total patient id-s:", len(subject_ids))
print("Unique patient id-s:", len(unique_subject_ids))

# Inspect distinct gender values.
gender_list = []

for row in rows:
   gender_list.append(row["gender"])

unique_genders = set(gender_list)   

print("Gender list unique:", unique_genders)

# Count records for each gender value.
for gender in sorted(unique_genders):
   gender_count = 0

   for row in rows:
      # If the row's gender matches the current category,
      # increase gender_count by 1.
      if row["gender"] == gender:
         gender_count += 1

   print(gender, gender_count)      

# Validate anchor_age values as integers.
ages = []
invalid_age_count = 0

for row in rows:
   try:
       age = int(row["anchor_age"])
       # Append the converted age to ages.
       ages.append(age)
   except ValueError:
       invalid_age_count += 1
       print("Invalid anchor_age:", row["anchor_age"])

print("Valid integer ages:", len(ages))
print("Invalid age values:", invalid_age_count)     

# Inspect the range of recorded anchor ages.
print("Minimum anchor_age:", min(ages))
print("Maximum anchor_age:", max(ages))

age_91_count = 0

for age in ages:
   if age == 91:
      age_91_count += 1

print("Total age 91:", age_91_count)   

# Validate anchor_year values as integers and inspect their range.
anchor_years = []
invalid_year_count = 0

for row in rows:
   try:
       year = int(row["anchor_year"])
       anchor_years.append(year)
   except ValueError:
       invalid_year_count += 1    
       print("Invalid year values:", invalid_year_count)

print("Total number of valid years", len(anchor_years))
print("Total number of invalid years", invalid_year_count)


# Inspect the range of recorded anchor years.
print("Minimum anchor year:", min(anchor_years))
print("Maximum anchor year:", max(anchor_years))

print("")
print("="*100)
print("")

# Inspect distinct anchor_year_group values and their counts.
year_groups = []

for row in rows:
    year_groups.append(row["anchor_year_group"])

unique_year_groups = set(year_groups)    

print("Unique year groups:", unique_year_groups)

# Count patients for each distinct year group.    
for unique_year_group in sorted(unique_year_groups):
    patient_count = 0

    for row in rows:
       if row["anchor_year_group"] == unique_year_group:
           patient_count += 1
    print(f"Year group: {unique_year_group}, how many patients in that group: {patient_count}")       

# Inspect non-empty date-of-death values.
dod_values = []

for row in rows:
   if row["dod"] != "":
      dod_values.append(row["dod"])

print("Qty:", len(dod_values))  
print("First 5:", dod_values[:5])    

# Validate non-empty date-of-death values.
valid_dod_dates = []
invalid_dod_count = 0

for value in dod_values:
   try:
      parsed_date = datetime.strptime(value, "%Y-%m-%d").date()
      valid_dod_dates.append(parsed_date)
   except ValueError:
      invalid_dod_count += 1
      print("Invalid dod:", value)  

print("Valid dod dates:", len(valid_dod_dates))      
print("Invalid dod values:", invalid_dod_count)

# Validate subject_id values as integers.
valid_id_count = 0
invalid_id_count = 0

for row in rows:
   try:
      valid_id = int(row["subject_id"])
      valid_id_count += 1
   except ValueError:
      invalid_id_count += 1
      print("Invalid id:", row["subject_id"])   

print("Valid id Nr:", valid_id_count)      
print("Invalid id Nb:", invalid_id_count)      