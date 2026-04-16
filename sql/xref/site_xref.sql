CREATE TABLE IF NOT EXISTS mdm_xref.site_xref (
    xref_id STRING,

    source_system STRING,
    source_id STRING,

    canonical_site_id STRING,
    golden_site_id STRING,

    match_score DOUBLE,
    match_type STRING,   -- EXACT / FUZZY / ML

    cluster_id STRING,

    is_active BOOLEAN,

    created_at TIMESTAMP
)
USING DELTA;