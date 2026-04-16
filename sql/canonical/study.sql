CREATE TABLE IF NOT EXISTS mdm_canonical.study (
    canonical_study_id STRING,
    cluster_id STRING,

    study_code STRING,
    study_name STRING,
    protocol_number STRING,

    therapeutic_area STRING,
    phase STRING,

    sponsor STRING,

    primary_source_system STRING,
    primary_source_id STRING,

    match_score DOUBLE,
    confidence_band STRING,

    created_at TIMESTAMP,
    updated_at TIMESTAMP
)
USING DELTA;