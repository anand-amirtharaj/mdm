CREATE TABLE IF NOT EXISTS mdm_canonical.canonical_audit (
    canonical_id STRING,
    entity_type STRING,

    cluster_id STRING,

    source_system STRING,
    source_id STRING,

    action STRING,   -- CREATE / UPDATE / MERGE

    previous_value STRING,
    new_value STRING,

    match_score DOUBLE,

    created_at TIMESTAMP
)
USING DELTA;