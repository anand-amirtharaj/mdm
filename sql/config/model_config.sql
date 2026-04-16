CREATE TABLE IF NOT EXISTS mdm_config.model_config (
    entity_type STRING,

    model_name STRING,

    model_version STRING,

    model_type STRING,   -- sklearn / xgboost / embedding

    feature_set_version STRING,

    active BOOLEAN,

    training_data_window STRING,

    created_at TIMESTAMP
)
USING DELTA;