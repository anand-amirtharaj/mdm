CREATE TABLE IF NOT EXISTS mdm_raw.site (
    source_system STRING,
    source_id STRING,

    payload STRING,   -- full raw JSON (optional but recommended)

    -- flattened common fields (optional)
    site_name STRING,
    address STRING,
    city STRING,
    state STRING,
    country STRING,
    zip_code STRING,

    ingestion_batch_id STRING,

    ingested_at TIMESTAMP
)
USING DELTA;