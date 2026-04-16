CREATE TABLE IF NOT EXISTS mdm_xref.xref_graph_edges (
    edge_id STRING,

    entity_type STRING,

    node_a STRING,   -- source_id or canonical_id
    node_b STRING,

    relationship_type STRING, -- SAME_ENTITY / RELATED_TO

    weight DOUBLE,

    cluster_id STRING,

    created_at TIMESTAMP
)
USING DELTA;