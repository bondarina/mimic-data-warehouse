"""
Explore the raw MIMIC-IV admissions dataset.

Purpose:
- Read the compressed CSV source file.
- Inspect column names.
- Count columns and records.
- Display the first 5 records.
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

# file_path = project_dir+"data/raw/mimic-iv-clinical-database-demo-2.2/hosp/admissions.csv.gz"
file_path = (
    project_dir
    / "data"
    / "raw"
    / "mimic-iv-clinical-database-demo-2.2"
    / "hosp"
    / "admissions.csv.gz"
)

# Read the compressed CSV without extracting it.
with gzip.open(file_path, mode="rt", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames
    rows = list(reader)

print("="*50)
print("="*50)
# Display dataset structure and records counts.
print("Column names:")
print(columns)   

print("\nNumber of columns:", len(columns))
print("Number of records:", len(rows))

print("\nFirst 5 records:")
print(rows[:5])

print("="*50)
print("="*50)
# Inspect sample values and their Python data types
print("\nSample values, their names, and data types:")

for column in columns:
    value = rows[0][column]
    print(f"Name: {column}, value: {repr(value)}, Python type: {type(value)}")

print("="*50)
print("="*50)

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

    print(f"In column {column} there are {empty_count} empty values.")
    empty_percentage = round((empty_count / len(rows) * 100), 2)
    print(f"Percentage of empty values is: {empty_percentage}%")
    print(f"In column {column} there are {whitespace_count} whitespace values.")

print("="*50)
print("="*50)
# Check hadm_id uniqueness.
hadm_ids = []

for row in rows:
    value = row["hadm_id"]
    hadm_ids.append(value)

unique_hadm_ids = set(hadm_ids)

print(f"Qty of all hadm_id is: {len(hadm_ids)}")
print(f"Qty of unique hadm_id is: {len(unique_hadm_ids)}")

print("="*50)
print("="*50)
# Validate hadm_id values as integers.
valid_hadm_ids = 0
invalid_hadm_ids = 0

for row in rows:
    try:
        int(row["hadm_id"])
        valid_hadm_ids += 1
    except ValueError:
         invalid_hadm_ids += 1 
         print('Invalid hadm_id:', repr(row["hadm_id"]))

print("Valid int hadm_ids:", valid_hadm_ids)    
print("Invalid int hadm_ids:", invalid_hadm_ids)       

# Validate subject_id values as integers.
valid_subject_ids = 0
invalid_subject_ids = 0

for row in rows:
    try:
        int(row["subject_id"])
        valid_subject_ids += 1
    except ValueError:
        invalid_subject_ids += 1
        print("\nInvalid subject_id:",repr(row["subject_id"]))

print("\nValid subject_id int values:", valid_subject_ids)        
print("Invalid subject_id int values:", invalid_subject_ids)  

print("="*50)
print("="*50)
patients_file_path = (
    project_dir
    / "data"
    / "raw"
    / "mimic-iv-clinical-database-demo-2.2"
    / "hosp"
    / "patients.csv.gz"
)
# or patients_file_path = file_path.parent / "patiens.csv.gz"

with gzip.open(patients_file_path, mode="rt", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames
    patients_rows = list(reader)

print("Patient records:", len(patients_rows))
print("Admission records:", len(rows))    

print("="*50)
print("="*50)
# Collect patient ids for reference checks.
patient_id_set = set ()
# NB!!!!!!!!!! 
# set() creates an empty set.
# {} creates an empty dictionary, not a set.
# {"101", "102"} creates a set with elements.
# set(existing_list) creates a set from a list.

for patients in patients_rows:
    patient_id_set.add(patients["subject_id"])

print(patient_id_set)

# Check whether each admission references an existing patient.
missing_patient_count = 0

for admission in rows:
    if admission["subject_id"] not in patient_id_set:
        missing_patient_count += 1
        print("hadm_id is:", admission["hadm_id"])
        print("subject_id is:", admission["subject_id"])

print("\nAdmissions without a matching patient:", missing_patient_count)

print("="*50)
print("="*50)
# Inspect distinct admission types and their counts.
admission_types = []

for row in rows:
    admission_types.append(row["admission_type"])

unique_admission_types = set(admission_types)
sorted_unique_admission_types = sorted(unique_admission_types)

total_qty = 0
for admission_type in sorted_unique_admission_types:
    admissions_qty = 0
    for row in rows:
        if row["admission_type"] == admission_type:
            admissions_qty += 1
    print(f"Admission type: {admission_type}, qty: {admissions_qty}")
    total_qty += admissions_qty
    
print("\nTotal admissions qty:", total_qty)

print("="*50)
print("="*50)
# Validate admission timestamps

# Use strptime() to parse strings into datetime objects and validate dates and times.
# Datetime objects support subtraction to calculate durations; strings do not.
# The displayed value may look unchanged, but its type is different.

valid_admittime_count = 0
invalid_admittime_count = 0

for row in rows:
    try:
        parsed = datetime.strptime(row["admittime"], "%Y-%m-%d %H:%M:%S")
        valid_admittime_count += 1
    except ValueError:
        invalid_admittime_count += 1
        print(f"Admission {row["hadm_id"]} has invalid admittime: {row["admittime"]}")    

print(f"Valid admittime qty: {valid_admittime_count}")
print(f"Invalid admittime qty: {invalid_admittime_count}")
print(parsed)

# Validate discharge timestamps.
valid_dicharge_count = 0
invalid_dicharge_count = 0

for row in rows:
    try:
        parsed = datetime.strptime(row["dischtime"], "%Y-%m-%d %H:%M:%S")
        valid_dicharge_count += 1
    except ValueError:
        invalid_dicharge_count += 1
        print(f"Admission {row["hadm_id"]} has invalid dicharge time: {row["dischtime"]}") 

print(f"\nValid dicharge time count: {valid_dicharge_count}")        
print(f"Invalid dicharge time count: {invalid_dicharge_count}")   

print("="*50)
print("="*50)
# Check for discharge timestamps earlier than admission timestamps.
invalid_order_count = 0
unparsed_count = 0

for row in rows:
    try:
       admittime = datetime.strptime(row["admittime"], "%Y-%m-%d %H:%M:%S")
       dischtime = datetime.strptime(row["dischtime"], "%Y-%m-%d %H:%M:%S")
       if dischtime < admittime:
           invalid_order_count += 1
           print(f"For admission {row["hadm_id"]} the dischtime {dischtime} is earlier than the admittime {admittime}")
    except ValueError:
        unparsed_count += 1
        print("Cannot compare timestamps for admission:", row["hadm_id"])

print(f"Invalid dates order qty: {invalid_order_count}")        

