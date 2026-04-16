class XrefWriter:
    """
    Persists XREF records into storage layer.
    """

    def write(self, xref_records: list, spark_table: str):

        df = self._to_df(xref_records)

        df.write.mode("append").saveAsTable(spark_table)

    def _to_df(self, records):
        from pyspark.sql import SparkSession

        spark = SparkSession.getActiveSession()

        return spark.createDataFrame(records)