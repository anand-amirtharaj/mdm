CREATE TABLE IF NOT EXISTS mdm_config.entity_config (
    entity_type STRING,

    enable_ml BOOLEAN,
    enable_rules BOOLEAN,
    enable_embeddings BOOLEAN,

    clustering_strategy STRING,

    xref_enabled BOOLEAN,

    canonical_enabled BOOLEAN,

    active BOOLEAN
)
USING DELTA;