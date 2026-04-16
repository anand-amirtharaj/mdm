CREATE TABLE IF NOT EXISTS mdm_golden.investigator (
    golden_investigator_id STRING,

    first_name STRING,
    last_name STRING,
    full_name STRING,

    email STRING,
    phone STRING,

    affiliation STRING,
    specialty STRING,

    country STRING,

    preferred_source_system STRING,
    preferred_source_id STRING,

    survivorship_strategy STRING,
    confidence_score DOUBLE,

    created_at TIMESTAMP,
    updated_at TIMESTAMP
)
USING DELTA;