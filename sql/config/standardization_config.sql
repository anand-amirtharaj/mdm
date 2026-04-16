CREATE TABLE IF NOT EXISTS mdm_config.standardization_config (
    entity_type STRING,

    field_name STRING,

    standardization_type STRING,  
    -- lowercase / trim / regex / lookup / dictionary / geo / phone / email

    rule_expression STRING,

    priority INT,

    active BOOLEAN,

    config_version STRING,

    updated_at TIMESTAMP
)
USING DELTA;