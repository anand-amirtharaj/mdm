CREATE TABLE IF NOT EXISTS mdm_canonical.investigator (
    canonical_investigator_id STRING,
    cluster_id STRING,

    first_name STRING,
    last_name STRING,
    full_name STRING,
    email STRING,
    phone STRING,

    affiliation STRING,
    specialty STRING,

    country STRING,

    primary_source_system STRING,
    primary_source_id STRING,

    match_score DOUBLE,
    confidence_band STRING,

    created_at TIMESTAMP,
    updated_at TIMESTAMP
)
USING DELTA;