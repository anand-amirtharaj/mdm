CREATE TABLE IF NOT EXISTS mdm_config.source_entity_mapping (
    source_system STRING,
    entity_type STRING,

    source_column STRING,
    canonical_column STRING,

    transformation_type STRING,  -- rename / derive / concat

    transformation_logic STRING, -- optional expression

    active BOOLEAN,

    config_version STRING,

    created_at TIMESTAMP
)
USING DELTA;