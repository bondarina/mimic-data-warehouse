# Data Layers

Planned layer responsibilities for the local MIMIC pipeline. (All three layers will be schemas inside PostgreSQL.)

| Aspect | Bronze | Silver | Gold |
| --- | --- | --- | --- |
| Purpose | Preserve incoming records and their origin | Prepare clean, consistent records | Provide tables for analysis |
| Input | CSV files from each learning batch | Bronze tables | Silver tables |
| Processing | Load source values and add ingestion metadata | Convert types, handle missing values and duplicates, validate keys and dates | Join patients and admissions, calculate length of stay, create summaries |
| Output | Raw patient and admission records with loading metadata | Prepared patient and admission tables | Admission-level table and summary tables |
| Row meaning | One received source record | One patient or one admission, depending on the table | One admission in the main table; one group in each summary |
| Quality checks | Expected columns, readable files, loaded row counts | Required keys, uniqueness, patient–admission relationships, timestamp validity | Unique admissions, correct joins, valid calculations and consistent totals |
