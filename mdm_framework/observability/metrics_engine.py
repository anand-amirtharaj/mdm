from pyspark.sql import functions as F


class MetricsEngine:

    def compute_match_rate(self, df):

        return df.groupBy("decision").count()

    def compute_precision_proxy(self, df):

        return df.filter(F.col("decision") == "MATCH") \
                 .agg(F.avg("final_score").alias("avg_match_confidence"))

    def compute_source_quality(self, df):

        return df.groupBy("source_system") \
                 .agg(
                     F.count("*").alias("records"),
                     F.avg("final_score").alias("avg_score")
                 )