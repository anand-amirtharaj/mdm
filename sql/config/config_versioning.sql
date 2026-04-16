CREATE TABLE IF NOT EXISTS mdm_config.config_versioning (
    config_name STRING,
    config_version STRING,

    is_active BOOLEAN,

    created_at TIMESTAMP,

    created_by STRING
)
USING DELTA;