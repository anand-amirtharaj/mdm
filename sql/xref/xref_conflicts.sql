CREATE TABLE IF NOT EXISTS mdm_xref.xref_conflicts (
    conflict_id STRING,

    entity_type STRING,

    source_system_a STRING,
    source_id_a STRING,

    source_system_b STRING,
    source_id_b STRING,

    conflict_type STRING,   -- MATCH_CONFLICT / ATTRIBUTE_CONFLICT

    similarity_score DOUBLE,

    resolution_status STRING, -- OPEN / RESOLVED / IGNORED

    resolved_by STRING,

    created_at TIMESTAMP,
    resolved_at TIMESTAMP
)
USING DELTA;