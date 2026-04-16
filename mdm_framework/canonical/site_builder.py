from pyspark.sql import functions as F


class SiteBuilder:
    """
    Builds canonical SITE entity from raw standardized input
    """

    def build(self, df):

        return df.select(
            F.col("source_system").alias("source_system"),
            F.col("source_id").alias("source_id"),

            F.col("site_id").alias("site_id"),

            F.lower(F.col("site_name")).alias("site_name"),
            F.lower(F.col("address")).alias("address"),

            F.col("city"),
            F.col("state"),
            F.col("country"),
            F.col("zip"),

            F.col("lat"),
            F.col("lon"),

            F.current_timestamp().alias("ingested_at")
        )