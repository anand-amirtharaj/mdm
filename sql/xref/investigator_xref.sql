CREATE TABLE IF NOT EXISTS mdm_xref.investigator_xref (
    xref_id STRING,

    source_system STRING,
    source_id STRING,

    canonical_investigator_id STRING,
    golden_investigator_id STRING,

    match_score DOUBLE,
    match_type STRING,

    cluster_id STRING,

    is_active BOOLEAN,

    created_at TIMESTAMP
)
USING DELTA;