CREATE TABLE IF NOT EXISTS mdm_raw.schema_history (
    source_system STRING,
    entity_type STRING,

    column_name STRING,
    data_type STRING,

    schema_version STRING,

    detected_at TIMESTAMP
)
USING DELTA;