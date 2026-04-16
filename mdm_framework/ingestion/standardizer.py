from pyspark.sql import functions as F


class Standardizer:

    def standardize(self, df):

        return df.select(

            F.lower(F.col("first_name")).alias("first_name"),
            F.lower(F.col("last_name")).alias("last_name"),

            F.col("site_name"),
            F.col("address"),
            F.col("city"),
            F.col("state"),
            F.col("country"),

            F.col("zip"),
            F.col("lat"),
            F.col("lon"),

            F.col("source_system"),
            F.col("source_id"),
            F.col("entity_type"),

            F.current_timestamp().alias("ingested_at")
        )