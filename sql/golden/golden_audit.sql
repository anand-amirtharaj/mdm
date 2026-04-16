CREATE TABLE IF NOT EXISTS mdm_golden.golden_audit (
    golden_id STRING,
    entity_type STRING,

    cluster_id STRING,

    source_system STRING,
    source_id STRING,

    attribute_name STRING,
    selected_value STRING,

    survivorship_rule STRING,
    rule_score DOUBLE,

    created_at TIMESTAMP
)
USING DELTA;