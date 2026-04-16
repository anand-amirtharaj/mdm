CREATE TABLE IF NOT EXISTS mdm_raw.investigator (
    source_system STRING,
    source_id STRING,

    payload STRING,

    first_name STRING,
    last_name STRING,
    email STRING,
    phone STRING,

    affiliation STRING,

    ingestion_batch_id STRING,

    ingested_at TIMESTAMP
)
USING DELTA;