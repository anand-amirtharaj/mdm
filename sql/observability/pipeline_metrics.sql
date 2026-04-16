CREATE TABLE IF NOT EXISTS mdm_observability.pipeline_metrics (
    entity_type STRING,
    stage STRING,

    record_count BIGINT,
    unique_source_records BIGINT,

    duplicate_rate DOUBLE,
    match_rate DOUBLE,
    cluster_count BIGINT,

    run_id STRING,

    timestamp TIMESTAMP
)
USING DELTA;