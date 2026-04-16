from pyspark.sql import SparkSession


class ConfigUtils:

    def __init__(self, spark: SparkSession):
        self.spark = spark

    def load(self, table_name):

        return self.spark.table(f"mdm_config.{table_name}")