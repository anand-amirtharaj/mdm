from pyspark.sql import functions as F


class InvestigatorBuilder:
    """
    Builds canonical INVESTIGATOR entity
    """

    def build(self, df):

        return df.select(
            F.col("source_system").alias("source_system"),
            F.col("source_id").alias("source_id"),

            F.col("investigator_id"),

            F.lower(F.col("first_name")).alias("first_name"),
            F.lower(F.col("last_name")).alias("last_name"),

            F.col("email"),
            F.col("phone"),

            F.col("site_id"),

            F.col("city"),
            F.col("state"),
            F.col("country"),

            F.col("lat"),
            F.col("lon"),

            F.current_timestamp().alias("ingested_at")
        )