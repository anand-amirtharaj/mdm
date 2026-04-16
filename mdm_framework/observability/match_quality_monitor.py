from pyspark.sql import functions as F


class MatchQualityMonitor:

    def monitor_band_distribution(self, df):

        return df.groupBy("decision").count()

    def monitor_score_distribution(self, df):

        return df.select(
            F.min("final_score").alias("min"),
            F.max("final_score").alias("max"),
            F.avg("final_score").alias("avg")
        )

    def low_confidence_alert(self, df):

        return df.filter(F.col("final_score") < 0.3)