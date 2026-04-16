from pyspark.sql import SparkSession


class RawReader:

    def __init__(self, spark: SparkSession):
        self.spark = spark

    def read(self, table_name):

        return self.spark.table(f"mdm_raw.{table_name}")