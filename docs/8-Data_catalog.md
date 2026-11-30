# Data Catalog — Gold Layer

## Overview

The Gold layer contains admission-level data and summaries for analysis.

Status: planned design. Data types and implementation details will be
confirmed during development.

Source: MIMIC-IV Clinical Database Demo v2.2.

## 1. gold.admissions

### Purpose

Provide hospital admission records enriched with selected patient
attributes and calculated length of stay.

### Grain

One row represents one hospital admission.

### Unique Row Key

`hadm_id`

### Sources

- silver.admissions
- silver.patients

The tables are joined on `subject_id`.
Each admission must match exactly one patient.

### Columns

| Column | Proposed type | Description | Source or calculation |
| --- | --- | --- | --- |
| hadm_id | INTEGER | Unique identifier of the hospital admission. Must not be NULL. | silver.admissions.hadm_id |
| subject_id | INTEGER | Identifier of the patient associated with the admission. Must not be NULL. Can repeat across different admissions. | silver.admissions.subject_id |
| gender | TEXT | Patient gender as recorded in the source, after Silver-layer preparation. | silver.patients.gender |
| admission_type | TEXT | Category of hospital admission. | silver.admissions.admission_type |
| admittime | TIMESTAMP WITHOUT TIME ZONE | Admission date and time. | silver.admissions.admittime |
| dischtime | TIMESTAMP WITHOUT TIME ZONE | Discharge date and time. | silver.admissions.dischtime |
| length_of_stay_hours | NUMERIC | Duration of the admission in decimal hours. May be NULL. | Difference between dischtime and admittime, expressed in hours. |

### Calculation Rules

- Calculate duration when both timestamps are available and
  `dischtime >= admittime`.
- Preserve fractional hours: 1 hour 30 minutes equals 1.5 hours.
- If either timestamp is missing or the discharge precedes the admission,
  set the duration to NULL and record the issue in data quality checks.
- NULL duration means that the duration could not be calculated reliably.
  It does not mean zero hours.
- Round values for presentation when needed; avoid rounding before
  calculating averages.

Source dates are shifted for deidentification and should not be
interpreted as actual calendar dates.

## 2. gold.admission_type_summary

### Purpose

Summarize admission counts and average length of stay by admission type.

### Grain

One row represents one admission type present in gold.admissions.

### Unique Grouping Key

`admission_type`

### Source

gold.admissions, grouped by `admission_type`.

### Columns

| Column | Proposed type | Description | Calculation |
| --- | --- | --- | --- |
| admission_type | TEXT | Admission category represented by the group. | Grouping field from gold.admissions |
| admission_count | BIGINT | Total number of admissions in this group, including those with NULL duration. | COUNT(*) |
| avg_length_of_stay_hours | NUMERIC | Average duration in decimal hours, considering only non-NULL durations. | AVG(length_of_stay_hours) |

### Calculation Rules

- Each admission contributes once to its admission-type group.
- Admissions with NULL duration contribute to admission_count,
  but not to the average duration.
- If all durations in a group are NULL, the average is NULL.
- If admission_type is NULL, retain those admissions in a separate
  NULL group. Do not silently exclude them.

Here, admission_type identifies a summary group. It is not necessarily
a physical PRIMARY KEY constraint, particularly if NULL is allowed.

## 3. gold.patient_admission_summary

### Purpose

Show how many admissions each patient has in the processed data.

### Grain

One row represents one patient with at least one admission
in gold.admissions.

### Unique Row Key

`subject_id`

### Source

gold.admissions, grouped by `subject_id`.

### Columns

| Column | Proposed type | Description | Calculation |
| --- | --- | --- | --- |
| subject_id | INTEGER | Unique patient identifier within this summary. Must not be NULL. | Grouping field from gold.admissions |
| admission_count | BIGINT | Number of admissions associated with this patient. | COUNT(*) |

### Calculation Rules

- Count admissions, not distinct patients.
- Include admissions even if their length of stay is NULL.
- Patients without admissions in gold.admissions do not appear
  in this summary.

## Scope of the Summaries

Both summaries describe all admissions currently available in
gold.admissions, across successfully processed batches.

They do not represent a patient's complete lifetime history or
hospital activity outside the selected dataset.

## Related Documentation

Detailed validation conditions and handling rules will be maintained
in docs/data_quality_rules.md.
