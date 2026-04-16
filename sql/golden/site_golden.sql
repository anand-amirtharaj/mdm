CREATE TABLE IF NOT EXISTS mdm_golden.site (
    golden_site_id STRING,

    site_name STRING,
    address STRING,
    city STRING,
    state STRING,
    country STRING,
    zip_code STRING,

    latitude DOUBLE,
    longitude DOUBLE,

    preferred_source_system STRING,
    preferred_source_id STRING,

    survivorship_strategy STRING,
    confidence_score DOUBLE,

    created_at TIMESTAMP,
    updated_at TIMESTAMP
)
USING DELTA;