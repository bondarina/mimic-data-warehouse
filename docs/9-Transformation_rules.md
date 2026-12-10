# Transformation Rules

This document records how source data is prepared and transformed
for the MIMIC data warehouse.

Status: initial draft. Rules marked as **Proposed** must be reviewed
during source data exploration before implementation.

## Workflow Reminder

> Explore the data while developing the documentation.
> Do not wait until all eight planning documents are complete.
> The data model, data flow, and data catalog begin as drafts
> and evolve as the source data becomes better understood.

### When to Start This Document

Start this document when the first transformation decisions are made.

Record known decisions immediately, such as:

- Joining patients and admissions on subject_id.
- Calculating length of stay in hours.
- Summarizing admissions by admission type and patient.

Keep uncertain decisions marked as Proposed.

### Recommended Working Order

1. **Explore the source tables.**
   Understand column meanings, sample values, missing values,
   key uniqueness, relationships, and timestamps.

2. **Record observations.**
   Describe what was actually found in the data.

3. **Define transformation rules.**
   Decide how the pipeline should handle each relevant situation.

4. **Update the design documents.**
   Revise the data model, data flow, and data catalog where needed.

5. **Implement and test.**
   Write transformations and checks that follow the documented rules.

Repeat this process when introducing another table, batch,
calculation, or processing stage.

### Observations vs. Rules

An observation describes the data:

> Some admissions have a missing discharge timestamp.

Only record this as a finding after verifying it.

A rule defines pipeline behavior:

> If the discharge timestamp is missing, leave the calculated
> length of stay as NULL.

A rule can cover a situation even if it does not occur in the
current dataset. Test such cases using synthetic test records.

### When to Update This Document

Update the relevant rule before implementing or changing a transformation.

Review the rules when:

- Source exploration reveals an unexpected value or condition.
- A new batch introduces a previously unseen case.
- A calculation or analytical requirement changes.
- A data quality check fails.
- The pipeline moves to another platform.

Keep the documentation, implementation, and tests consistent.

## Relationship to Other Documents

| Document | Purpose |
| --- | --- |
| Data model | Tables, columns, keys, relationships, and what one row represents |
| Data flow | How data moves between sources and warehouse layers |
| Data catalog | Column meanings, types, units, and interpretation of analytical results |
| Transformation rules | Processing decisions, validation conditions, and actions when conditions are not met |

For the initial project, validation rules and error-handling decisions
will be kept here alongside transformation rules.
A separate data quality rules document is not required yet.

## Source Exploration Checklist

- [ ] Review the meanings of all patients and admissions columns.
- [x] Inspect sample records and value formats.
- [x] Count rows and missing values.
- [x] Check subject_id uniqueness in patients.
- [ ] Check hadm_id uniqueness in admissions.
- [ ] Check whether every admission references an existing patient.
- [ ] Inspect admission_type values, including missing or blank values.
- [ ] Check timestamp formats and parsing.
- [ ] Check for discharge timestamps earlier than admission timestamps.
- [ ] Record findings and review the proposed rules below.

## Source Exploration Findings
### Patients — Data Type Exploration

**Source:** `patients.csv.gz`

**Exploration script:** `scripts/explore_patients.py`

#### Findings

Sample values from the first record were inspected using Python's built-in `type()` function.

All inspected values were returned as strings (`str`) by `csv.DictReader`.

| Column | Observed Python Type | Proposed Target Type |
|---|---|---|
| subject_id | str | INTEGER |
| gender | str | VARCHAR |
| anchor_age | str | INTEGER |
| anchor_year | str | INTEGER |
| anchor_year_group | str | VARCHAR |
| dod | str | DATE |

#### Transformation Considerations

- CSV values are read as strings by default.
- Raw source values should remain unchanged.
- Data type conversion is planned for the Silver layer.
- Target data types are preliminary and require further validation.
- Missing values must be investigated before implementing type conversion.

**Status:** Initial sample inspection completed.
Full-column validation is pending.

### Patients — Empty and Whitespace-Only Values

- Inspected all 100 records across six columns.
- `dod` contains 69 empty strings (69%).
- The other five columns contain no empty strings.
- No whitespace-only values were found in any column.
- Source values were not modified.

These checks cover empty strings and whitespace-only values.
Other possible missing-value markers have not yet been assessed.

### Patients — Identifier Uniqueness

- Checked all 100 records.
- Found 100 distinct `subject_id` values.
- No duplicate patient identifiers were found.
- Previous checks found no empty or whitespace-only identifiers.
- All 100 `subject_id` values can be parsed as integers.
- No integer parsing errors were found.

### Patients — Gender Values

- Observed two distinct values in `gender`: `F` and `M`.
- `F`: 43 records.
- `M`: 57 records.
- Category counts total 100, matching the dataset row count.
- No empty or whitespace-only values were found in this column.

### Patients — Anchor Age

- All 100 `anchor_age` values can be parsed as integers.
- Observed minimum: 21; observed maximum: 91.
- Three records have `anchor_age = 91`.
- According to the source documentation, 91 represents
  patients older than 89 in their anchor year.
- The observed range is a dataset finding, not a validation
  rule for future batches.
- Source values were not modified.

### Patients — Anchor Year

- All 100 `anchor_year` values can be parsed as integers.
- Observed minimum: 2110; observed maximum: 2201.
- These are shifted reference years, not actual calendar years.
- The observed range is not a validation rule for future batches.
- Source values were not modified.

### Patients — Anchor Year Groups

- Observed two distinct `anchor_year_group` values:
  - `2011 - 2013`: 43 patients.
  - `2014 - 2016`: 57 patients.
- Group counts total 100, matching the dataset row count.
- These ranges describe the possible real years corresponding
  to each patient's shifted anchor year, not all admission dates.
- Source values were not modified.

### Patients — Date of Death

- Found 69 empty strings and 31 non-empty values.
- All 31 non-empty values were successfully parsed using
  `datetime.strptime(value, "%Y-%m-%d").date()`.
- No date parsing errors were found.
- Empty values do not establish that a patient is alive.
- Source values were not modified.

### Admissions — Empty and Whitespace-Only Values

Inspected all 275 records across 16 columns.

| Column | Empty strings | Percentage |
| --- | ---: | ---: |
| deathtime | 260 | 94.55% |
| discharge_location | 42 | 15.27% |
| marital_status | 12 | 4.36% |
| edregtime | 93 | 33.82% |
| edouttime | 93 | 33.82% |

- The other 11 columns contain no empty strings.
- No whitespace-only values were found in any column.
- Equal missing-value counts in edregtime and edouttime do not
  establish that the same records are missing both values.
- Other possible missing-value markers have not yet been assessed.
- Source values were not modified.

### Admissions — Identifier Uniqueness

- Checked all 275 records.
- Found 275 distinct hadm_id values.
- No duplicate admission identifiers were found.
- Previous checks found no empty or whitespace-only hadm_id values.

### Admissions — Identifier Integer Conversion

- All 275 hadm_id values can be parsed as integers.
- All 275 subject_id values can be parsed as integers.
- No integer parsing errors were found in either column.
- Source values were not modified.

### Admissions — Patient References

- Checked subject_id references for all 275 admissions
  against the patients dataset.
- Every admission references an existing patient.
- Admissions without a matching patient: 0.
- Compared source identifiers as strings.
- Source values were not modified.

### Admissions — Admission Types

| admission_type | Count |
| --- | ---: |
| AMBULATORY OBSERVATION | 5 |
| DIRECT EMER. | 15 |
| DIRECT OBSERVATION | 7 |
| ELECTIVE | 13 |
| EU OBSERVATION | 30 |
| EW EMER. | 104 |
| OBSERVATION ADMIT | 45 |
| SURGICAL SAME DAY ADMISSION | 18 |
| URGENT | 38 |

- Observed 9 distinct categories.
- Counts total 275, matching the admission row count.
- Previous checks found no empty or whitespace-only values.
- Source categories were preserved without modification.

### Admissions — Admission and Discharge Timestamps

- All 275 admittime values were successfully parsed.
- All 275 dischtime values were successfully parsed.
- Parsing used the format "%Y-%m-%d %H:%M:%S".
- No admissions had dischtime earlier than admittime.
- Equal timestamps were not counted as invalid order.
- Source values were not modified.

## Initial Transformation Rules

The following rules describe the intended first version.
They do not imply that the transformations are already implemented.

### TR-01 — Preserve Source Data

**Status:** Planned

Keep the original downloaded files unchanged.

Load source records into Bronze with metadata identifying
the source file, batch, and ingestion time.

Apply cleaning and analytical transformations in subsequent layers.

### TR-02 — Prepare Silver Data

**Status:** Proposed — details pending source exploration

Convert source values into appropriate PostgreSQL types.

Define explicit handling for:

- Missing and blank values.
- Invalid numeric or timestamp values.
- Duplicate identifiers.
- Conflicting records with the same identifier.

Do not silently remove records or choose between conflicting
duplicates without a documented rule.

#### Patients — Column Types and Missing Values

| Column | Target PostgreSQL type | Missing-value handling |
| --- | --- | --- |
| subject_id | INTEGER | Required; missing values fail validation |
| gender | VARCHAR(1) | Required in the initial pipeline |
| anchor_age | INTEGER | Required; missing values fail validation |
| anchor_year | INTEGER | Required; missing values fail validation |
| anchor_year_group | VARCHAR(20) | Required in the initial pipeline |
| dod | DATE | Convert empty strings to SQL NULL |

Preserve anchor_age = 91 as the source's encoded age group.
Do not replace it with NULL or interpret it as an exact age.

Invalid non-empty dates and failed integer conversions are
validation errors, not missing values.

#### Patients — Duplicate Identifiers Within a Batch

**Status:** Agreed; not implemented.

Each incoming patient batch must contain unique subject_id values.

If an identifier occurs more than once:
- Fail validation, even if the records are identical.
- Report the duplicated identifier.
- Do not silently remove duplicates or select a record.
- Do not apply the batch to Silver; preserve the Bronze records
  for investigation.

  #### Patients — Identifiers Already Present in Silver

**Status:** Agreed; not implemented.

After type conversion and missing-value handling, compare incoming
patients with existing Silver records using subject_id.

- New identifier: insert the patient.
- Existing identifier with identical patient fields: keep the
  existing record unchanged; do not insert a duplicate.
- Existing identifier with different patient fields: fail validation
  and report the conflict. Do not apply the batch to Silver.

Compare gender, anchor_age, anchor_year, anchor_year_group, and dod.
Two NULL dod values count as equal for this comparison.
Loading metadata is excluded from the comparison.

Updates to existing patient records will be introduced separately.

#### Patients — Gender Validation

**Status:** Proposed; not implemented.

Accept only the exact values F and M.

An empty, whitespace-only, or unexpected value fails validation.
Report the subject_id and the original value.
Do not apply the batch to Silver.

Do not automatically change letter case or replace unexpected
values with a known category.
Review the rule if a future source version introduces new categories.

#### Patients — Empty and Whitespace-Only Values

**Status:** Proposed; not implemented.

Treat empty strings and strings containing only whitespace
as missing values.

- dod: convert missing values to SQL NULL.
- Required fields: missing values fail validation and prevent
  the batch from being applied to Silver.

Do not automatically interpret literal strings such as "NULL",
"None", or "UNKNOWN" as missing values.

Use whitespace stripping to detect whitespace-only values.
This rule does not authorize trimming non-empty values.
Preserve the original source values in Bronze.

#### Patients — Batch Validation and Failure Handling

**Status:** Agreed; not implemented.

Validate the entire patient batch before applying changes to Silver.

If any required check fails:
- Mark the batch as failed.
- Record the batch identifier, source row reference, failed check,
  and error details.
- Preserve the source records in Bronze.
- Leave Silver unchanged.
- Do not mark the batch as successfully processed.

Apply all Silver changes in one database transaction.
If a write fails, roll back the transaction.

Mark the batch as successfully processed only when its Silver
changes are committed.

### TR-03 — Validate Patient–Admission Relationships

**Status:** Planned check; failure handling to be decided

Each prepared admission must reference one patient through subject_id.

The intended Silver keys are:

- silver.patients: subject_id
- silver.admissions: hadm_id

Before constructing Gold, check that:

- Patient identifiers are unique in silver.patients.
- Admission identifiers are unique in silver.admissions.
- Every admission matches a patient.

Decide how failed records are handled before implementing the join.
Do not silently lose admissions or multiply them during the join.

### TR-04 — Build gold.admissions

**Status:** Planned

Join silver.admissions with silver.patients on subject_id.

Keep one row per hospital admission, uniquely identified by hadm_id.

Include:

- hadm_id
- subject_id
- gender
- admission_type
- admittime
- dischtime
- length_of_stay_hours

The gender field comes from silver.patients.
Admission fields come from silver.admissions.
Length of stay is calculated.

### TR-05 — Calculate Length of Stay

**Status:** Proposed

Calculate length_of_stay_hours as the difference between
dischtime and admittime, expressed in decimal hours.

| Condition | Result |
| --- | --- |
| Both timestamps are valid and dischtime >= admittime | Calculate duration in hours |
| Either timestamp is missing | Set duration to NULL |
| dischtime < admittime | Set duration to NULL and flag the invalid timestamp order |

Distinguish missing timestamps from invalid timestamp order
in data quality results.

Additional rules:

- Preserve fractional hours: 90 minutes equals 1.5 hours.
- Equal timestamps produce a duration of zero hours.
- NULL means the duration could not be calculated reliably.
- Do not replace an unknown duration with zero.
- Avoid rounding individual durations before calculating averages.

Handling of source values that cannot be parsed as timestamps
must be defined during Silver-layer preparation.

### TR-06 — Summarize Admissions by Type

**Status:** Planned aggregation; missing-category policy proposed

Source: gold.admissions.

Group by admission_type and calculate:

- admission_count: COUNT(*)
- avg_length_of_stay_hours: AVG(length_of_stay_hours)

Count all admissions in each group, including those with NULL duration.

Calculate the average using only non-NULL durations.
If a group has no valid durations, its average remains NULL.

Proposed missing-category policy:
retain NULL admission types as a separate group.
Confirm this policy after exploring the source values.

### TR-07 — Summarize Admissions by Patient

**Status:** Planned

Source: gold.admissions.

Group by subject_id and calculate admission_count using COUNT(*).

Include admissions with NULL duration.

The result contains one row per patient with at least one admission
in gold.admissions. Patients without admissions do not appear.

### TR-08 — Define Summary Coverage

**Status:** Planned

Both summaries describe all admissions currently available
in gold.admissions across successfully processed batches.

They do not describe only the latest batch.

The incremental implementation must preserve this meaning
when additional batches are processed.

## Open Decisions

Resolve these during exploration and implementation planning:

- Exact PostgreSQL column types.
- Treatment of blank strings and missing categorical values.
- Handling of invalid timestamp formats.
- Handling of duplicate and conflicting records.
- Handling of admissions without a matching patient.
- Where data quality failures are recorded.
- Whether Gold outputs are tables or views.
- How subsequent batches update existing outputs.

## Rule Documentation Template

Use this template when adding a new rule:

### TR-XX — Rule Name

**Status:** Proposed / Agreed / Implemented

**Layer:** Bronze / Silver / Gold

**Input:** Source tables and columns.

**Condition:** When the rule applies.

**Transformation or action:** What the pipeline does.

**Output:** Resulting values or records.

**Validation:** How the behavior is checked.

**Reason:** Why this decision was made.


## Missing Values: Interpretation and Handling

Determine which source values represent missing information
for each field during source exploration.

Potential cases include:

- Empty strings.
- Strings containing only whitespace.
- Special markers used by the source.

Do not automatically treat every special marker as NULL.
For example, the string UNKNOWN may be a meaningful source category.

NULL is not equivalent to zero.
A missing discharge timestamp does not mean a stay of zero hours.

Depending on the field, the agreed rule may:

- Preserve the missing value as NULL.
- Substitute a value supported by the field's meaning.
- Exclude the record from Silver and retain it for investigation.

Any substitution or exclusion must be explicitly documented.

### Proposed Examples

| Table / field | Situation | Proposed handling | Reason | Validation |
| --- | --- | --- | --- | --- |
| patients.subject_id | Missing identifier | Do not admit the record into Silver. Decide separately how rejected records are retained. | A patient without an identifier cannot be reliably linked to admissions. | No NULL patient identifiers in Silver. |
| admissions.dischtime | Missing discharge timestamp | Preserve NULL; set length_of_stay_hours to NULL. | Duration cannot be calculated without an end timestamp. | Duration remains NULL when either required timestamp is missing. |

These are proposed rules, not confirmed observations about the dataset.

## Documentation Responsibilities

- **Data catalog:** describes what each field means.
- **Transformation rules:** describes how values are produced and how problematic cases are handled.
- **Tests:** verify that the documented rules are followed.
