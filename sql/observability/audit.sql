CREATE TABLE IF NOT EXISTS mdm_observability.audit_log (
    audit_id STRING,

    run_id STRING,
    entity_type STRING,

    action_type STRING,  
    -- INGESTION_RUN / MATCHING_RUN / CLUSTERING_RUN / GOLDEN_RUN
    -- REPLAY_RUN / MODEL_TRAIN / CONFIG_CHANGE / MANUAL_OVERRIDE

    stage STRING,

    status STRING,       -- STARTED / SUCCESS / FAILED

    triggered_by STRING, -- system / user / scheduler

    source_system STRING,

    record_count BIGINT,

    error_message STRING,

    metadata MAP<STRING, STRING>,

    started_at TIMESTAMP,
    completed_at TIMESTAMP
)
USING DELTA;