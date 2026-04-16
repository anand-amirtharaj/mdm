from pyspark.sql import functions as F


class AuditLogger:

    def log_decisions(self, df):

        return df.select(
            "source_id",
            "cluster_id",
            "ml_score",
            "rule_score",
            "final_score",
            "decision",
            "source_system",
            F.current_timestamp().alias("logged_at")
        )

    def log_golden_changes(self, before_df, after_df):

        return after_df.join(
            before_df,
            "cluster_id",
            "left"
        ).withColumn(
            "change_detected",
            F.lit(True)
        )