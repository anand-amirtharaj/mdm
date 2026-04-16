CREATE TABLE IF NOT EXISTS mdm_config.survivorship_config (
    entity_type STRING,

    attribute_name STRING,

    rule_type STRING,  -- latest / source_priority / frequency / weighted

    priority_order ARRAY<STRING>,

    weight_map MAP<STRING, DOUBLE>,

    active BOOLEAN,

    config_version STRING
)
USING DELTA;