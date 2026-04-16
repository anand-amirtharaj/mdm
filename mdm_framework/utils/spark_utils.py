from pyspark.sql import functions as F


class SparkUtils:

    def add_ingestion_metadata(self, df, source_system):

        return df.withColumn("source_system", F.lit(source_system)) \
                 .withColumn("ingested_at", F.current_timestamp())

    def deduplicate(self, df, key):

        return df.dropDuplicates([key])