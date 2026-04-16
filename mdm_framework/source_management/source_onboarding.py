from pyspark.sql import functions as F


class SourceOnboarding:

    def __init__(self, spark):
        self.spark = spark

    def onboard_source(self, source_config):

        """
        Example source_config:
        {
            "source_system": "CTMS_X",
            "entity_type": "SITE",
            "landing_table": "ctms_x_site",
            "format": "delta",
            "active": true
        }
        """

        df = self.spark.createDataFrame([source_config])

        df.write.mode("append").saveAsTable("mdm_config.source_registry")

        return df