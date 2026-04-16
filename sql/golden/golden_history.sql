CREATE TABLE IF NOT EXISTS mdm_golden.golden_history (
    golden_id STRING,
    entity_type STRING,

    attribute_name STRING,
    old_value STRING,
    new_value STRING,

    change_reason STRING,

    valid_from TIMESTAMP,
    valid_to TIMESTAMP,

    is_current BOOLEAN
)
USING DELTA;