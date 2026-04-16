from pyspark.sql import functions as F


class RawWriter:

    def write(self, df, table_name):

        df_with_meta = df.withColumn(
            "raw_ingested_at",
            F.current_timestamp()
        ).withColumn(
            "raw_batch_id",
            F.expr("uuid()")
        )

        df_with_meta.write \
            .mode("append") \
            .format("delta") \
            .saveAsTable(f"mdm_raw.{table_name}")

        return df_with_meta