from pyspark.sql import DataFrame


class ConfigLoader:
    """
    Loads configuration tables from Delta / Spark catalog
    """

    def __init__(self, spark):
        self.spark = spark

    def load(self, table_name: str) -> DataFrame:
        return self.spark.table(table_name)

    def load_all(self, tables: list) -> dict:
        return {t: self.load(t) for t in tables}