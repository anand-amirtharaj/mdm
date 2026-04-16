from pyspark.sql import functions as F


class RawMetadataTracker:

    def enrich(self, df):

        return df.withColumn(
            "raw_source",
            F.col("source_system")
        ).withColumn(
            "raw_record_hash",
            F.sha2(F.concat_ws("||", *df.columns), 256)
        ).withColumn(
            "raw_loaded_at",
            F.current_timestamp()
        )