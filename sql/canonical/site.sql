CREATE TABLE IF NOT EXISTS mdm_canonical.site (
    canonical_site_id STRING,
    cluster_id STRING,

    site_name STRING,
    address STRING,
    city STRING,
    state STRING,
    country STRING,
    zip_code STRING,

    latitude DOUBLE,
    longitude DOUBLE,

    primary_source_system STRING,
    primary_source_id STRING,

    match_score DOUBLE,
    confidence_band STRING,

    created_at TIMESTAMP,
    updated_at TIMESTAMP
)
USING DELTA;