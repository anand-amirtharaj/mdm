CREATE TABLE IF NOT EXISTS mdm_config.source_registry (
    source_system STRING,
    entity_type STRING,

    format STRING,
    landing_path STRING,

    active BOOLEAN,
    priority INT,

    schema_version STRING,

    registered_at TIMESTAMP,
    updated_at TIMESTAMP
)
USING DELTA;