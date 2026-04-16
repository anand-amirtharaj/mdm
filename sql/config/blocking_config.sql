CREATE TABLE IF NOT EXISTS mdm_config.blocking_config (
    entity_type STRING,

    block_type STRING,   -- exact / prefix / phonetic / geo

    column_list ARRAY<STRING>,

    parameters MAP<STRING, STRING>,

    active BOOLEAN,

    config_version STRING,

    created_at TIMESTAMP
)
USING DELTA;