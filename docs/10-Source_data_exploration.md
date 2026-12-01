# Source Data Exploration

This document records the meaning of source fields and findings
from exploring the MIMIC-IV Clinical Database Demo v2.2 dataset.

Field descriptions come from the source documentation.
Actual file contents and data quality will be checked separately.

## Data Source

- [MIMIC-IV Clinical Database Demo v2.2 — PhysioNet](https://physionet.org/content/mimic-iv-demo/2.2/)
- [Official patients table documentation](https://mimic.mit.edu/docs/iv/modules/hosp/patients.html)

## 1. patients — Column Meanings

The patients table contains one row per patient.
Its primary key is subject_id.

### Documented Types and Constraints

The following types and constraints describe the source schema.
They do not replace checks of the downloaded CSV files.

| Column | Documented PostgreSQL type |
| --- | --- |
| subject_id | INTEGER NOT NULL |
| gender | VARCHAR(1) NOT NULL |
| anchor_age | INTEGER NOT NULL |
| anchor_year | INTEGER NOT NULL |
| anchor_year_group | VARCHAR(255) NOT NULL |
| dod | TIMESTAMP(0) |

### Field Descriptions

| Column | Meaning | Important details |
| --- | --- | --- |
| subject_id | Unique patient identifier. | Unique within patients. The same identifier can appear in multiple rows of related tables, such as admissions. |
| gender | Patient sex, described in the documentation as “genotypical sex.” | A patient-level attribute. |
| anchor_age | Patient age in the anchor_year. | Not necessarily the age at admission. Ages above 89 in the anchor year are represented by the value 91. |
| anchor_year | A shifted reference year assigned to the patient for deidentification. | Not the actual calendar year. Interpret it together with anchor_age and anchor_year_group. |
| anchor_year_group | The range of actual calendar years corresponding to the patient's anchor_year. | Provides an approximate real-world period, not an exact year. |
| dod | Deidentified date of death. | May be NULL. A missing value does not establish that the patient is alive. Deaths occurring more than one year after hospital discharge are censored, according to the source documentation. |

### Understanding the Anchor Fields

Example from the source documentation:

- anchor_year = 2153
- anchor_age = 60
- anchor_year_group = 2008–2010

Interpretation:

The patient was 60 years old in the shifted year 2153.
That shifted year corresponds to one of the actual years
2008, 2009, or 2010.

Therefore, anchor_age must not automatically be interpreted
as the patient's age at every admission.

### Interpretation Notes

- subject_id identifies a patient, not an admission.
- An identifier does not indicate chronological order.
- Shifted dates should not be treated as actual calendar dates.
- NULL means missing or unavailable information; it does not mean zero.
- Source documentation describes expected structure and meaning.
  Data profiling checks whether the downloaded files match those expectations.

### Status

- [x] Review the meaning of all six patients columns.
- [x] Record documented types and constraints.
- [x] Document the interpretation of the anchor fields.
- [ ] Verify actual values, missing values, and key uniqueness.

## 2. patients — Data Profiling

Status: pending.

Record verified findings below after inspecting the source file.

| Check | Result | Notes or follow-up |
| --- | --- | --- |
| Number of rows | Pending | |
| Number and names of columns | Pending | |
| Missing values by column | Pending | |
| Empty strings or whitespace-only values | Pending | |
| Uniqueness of subject_id | Pending | |
| Duplicate rows | Pending | |
| Distinct gender values | Pending | |
| Values and ranges of anchor fields | Pending | |
| Format and missing values of dod | Pending | |

## Observations and Processing Decisions

Keep observations separate from decisions:

- **Observation:** something verified in the source data.
- **Processing decision:** how the pipeline will handle that situation.

Record observations in this document.
Record agreed handling rules in transformation_rules.md.

Do not describe a proposed or hypothetical issue as an observed finding.
