CREATE TABLE IF NOT EXISTS mdm_config.threshold_config (
    entity_type STRING,

    match_threshold DOUBLE,
    review_threshold DOUBLE,
    reject_threshold DOUBLE,

    confidence_adjustment DOUBLE,

    config_version STRING,

    updated_at TIMESTAMP
)
USING DELTA;