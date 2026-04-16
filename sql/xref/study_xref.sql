CREATE TABLE IF NOT EXISTS mdm_xref.study_xref (
    xref_id STRING,

    source_system STRING,
    source_id STRING,

    canonical_study_id STRING,
    golden_study_id STRING,

    match_score DOUBLE,
    match_type STRING,

    cluster_id STRING,

    is_active BOOLEAN,

    created_at TIMESTAMP
)
USING DELTA;