CREATE TABLE IF NOT EXISTS mdm_config.feature_config (
    entity_type STRING,

    feature_name STRING,

    feature_type STRING,   -- string_sim / geo / embedding / rule

    source_columns ARRAY<STRING>,

    transformation STRING,

    weight DOUBLE,

    active BOOLEAN,

    config_version STRING
)
USING DELTA;