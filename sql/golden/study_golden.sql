CREATE TABLE IF NOT EXISTS mdm_golden.study (
    golden_study_id STRING,

    study_code STRING,
    study_name STRING,
    protocol_number STRING,

    therapeutic_area STRING,
    phase STRING,
    sponsor STRING,

    preferred_source_system STRING,
    preferred_source_id STRING,

    survivorship_strategy STRING,
    confidence_score DOUBLE,

    created_at TIMESTAMP,
    updated_at TIMESTAMP
)
USING DELTA;