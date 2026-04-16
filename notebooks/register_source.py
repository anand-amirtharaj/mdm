from pyspark.sql import functions as F


class RegisterSource:

    def __init__(self, spark):
        self.spark = spark

    def register(self, source_config):

        """
        source_config example:
        {
            "source_system": "CTMS_NEW",
            "entity_type": "SITE",
            "format": "delta",
            "active": True,
            "priority": 1
        }
        """

        df = self.spark.createDataFrame([source_config])

        df = df.withColumn("registered_at", F.current_timestamp())

        df.write.mode("append").saveAsTable("mdm_config.source_registry")

        return df