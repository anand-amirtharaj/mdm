CREATE TABLE IF NOT EXISTS mdm_config.source_schema_profile (
    source_system STRING,
    entity_type STRING,

    column_name STRING,
    data_type STRING,

    nullable BOOLEAN,

    sample_values ARRAY<STRING>,

    schema_version STRING,

    captured_at TIMESTAMP
)
USING DELTA;