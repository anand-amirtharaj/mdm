from pyspark.sql import functions as F


class LineageTracker:
    """
    Tracks lineage of records across the entire MDM pipeline.
    """

    # -------------------------
    # CAPTURE RAW LINEAGE
    # -------------------------
    def capture_source_lineage(self, df):

        return df.withColumn(
            "lineage_stage",
            F.lit("INGESTION")
        ).withColumn(
            "lineage_timestamp",
            F.current_timestamp()
        )

    # -------------------------
    # BLOCKING LINEAGE
    # -------------------------
    def capture_blocking_lineage(self, df):

        return df.withColumn(
            "lineage_stage",
            F.lit("BLOCKING")
        )

    # -------------------------
    # MATCHING LINEAGE
    # -------------------------
    def capture_matching_lineage(self, df):

        return df.withColumn(
            "lineage_stage",
            F.lit("MATCHING")
        )

    # -------------------------
    # CLUSTER LINEAGE
    # -------------------------
    def capture_cluster_lineage(self, df):

        return df.withColumn(
            "lineage_stage",
            F.lit("CLUSTERING")
        )

    # -------------------------
    # GOLDEN LINEAGE (FINAL)
    # -------------------------
    def capture_golden_lineage(self, df):

        return df.withColumn(
            "lineage_stage",
            F.lit("GOLDEN_RECORD")
        ).withColumn(
            "golden_created_at",
            F.current_timestamp()
        )

    # -------------------------
    # FULL TRACE SUMMARY
    # -------------------------
    def build_lineage_trace(self, df):

        return df.select(
            "source_id",
            "cluster_id",
            "source_system",
            "decision",
            "final_score",
            "lineage_stage",
            "ingested_at",
            F.current_timestamp().alias("trace_generated_at")
        )