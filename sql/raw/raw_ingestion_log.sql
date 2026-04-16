CREATE TABLE IF NOT EXISTS mdm_raw.ingestion_log (
    ingestion_batch_id STRING,

    source_system STRING,
    entity_type STRING,

    file_name STRING,
    file_path STRING,

    record_count BIGINT,

    status STRING,  -- STARTED / SUCCESS / FAILED

    error_message STRING,

    started_at TIMESTAMP,
    completed_at TIMESTAMP
)
USING DELTA;