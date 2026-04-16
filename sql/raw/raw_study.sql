CREATE TABLE IF NOT EXISTS mdm_raw.study (
    source_system STRING,
    source_id STRING,

    payload STRING,

    study_code STRING,
    study_name STRING,
    protocol_number STRING,

    sponsor STRING,
    phase STRING,

    ingestion_batch_id STRING,

    ingested_at TIMESTAMP
)
USING DELTA;