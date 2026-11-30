# Naming Conventions

Naming rules for the local MIMIC data warehouse.

## General Rules

- Use English names.
- Use lowercase letters and snake_case: words separated by underscores.
- Choose descriptive names and avoid spaces or hyphens in SQL identifiers.
- Preserve original MIMIC column names where their meaning is unchanged.
- Avoid SQL reserved words as names.

Examples: admission_type, source_file, loaded_at.

## Database and Schemas

Database name: mimic_dwh

Schemas:
- bronze — incoming records and ingestion metadata.
- silver — cleaned and validated records.
- gold — analytical tables and summaries.

## Tables

Bronze and Silver tables use the source table names.
The schema identifies the processing layer.

| Layer | Proposed table | Meaning of one row |
| --- | --- | --- |
| Bronze | bronze.patients | One received patient record |
| Bronze | bronze.admissions | One received admission record |
| Silver | silver.patients | One patient |
| Silver | silver.admissions | One hospital admission |
| Gold | gold.admissions | One admission enriched for analysis |
| Gold | gold.admission_type_summary | One admission type |
| Gold | gold.patient_admission_summary | One patient with admission statistics |

These are proposed names; the final tables will be confirmed during modeling.

Prefixes such as dim_ and fact_ are reserved for tables explicitly
designed as dimensions and facts.

## Columns and Keys

Preserve source identifiers:
- subject_id — patient identifier.
- hadm_id — admission identifier.

Preserve source names such as admittime and dischtime when their
meaning is unchanged. These are exceptions to the snake_case convention.

Use descriptive names for derived columns:
- length_of_stay_hours — admission duration expressed in hours.
- admission_count — number of admissions.
- avg_length_of_stay_hours — average admission duration in hours.

Include units in the names of duration columns.

## Loading Metadata

Use the prefix ingestion_ for metadata added by our pipeline:

- ingestion_source_file — source file name.
- ingestion_batch_id — identifier of the learning batch.
- ingestion_loaded_at — timestamp when the record was loaded.

This prefix distinguishes pipeline metadata from source fields.

## Python and SQL Files

Use lowercase names with underscores.

Examples:
- src/ingest.py
- sql/bronze/create_tables.sql
- sql/silver/transform_patients.sql
- sql/silver/transform_admissions.sql
- sql/gold/build_admissions.sql
- tests/test_ingestion.py
- tests/check_silver_keys.sql

Use verbs in script names to describe their action:
create_, load_, transform_, build_, or check_.

## Learning Batches

Use zero-padded batch identifiers:

- batch_001
- batch_002
- batch_003

Keep the original downloaded dataset unchanged.
Store prepared learning batches separately from the original files.

## Documentation

Use descriptive lowercase file names:

- requirements.md
- data_architecture.drawio
- data_architecture.png
- data_layers.md
- naming_conventions.md
- data_model.drawio
- data_flow.drawio
- data_catalog.md

README.md keeps its conventional uppercase name.
