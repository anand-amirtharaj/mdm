from pyspark.sql import functions as F


class SourceRegistryManager:

    def __init__(self, spark):
        self.spark = spark

    def get_active_sources(self):

        return self.spark.table("mdm_config.source_registry") \
            .filter(F.col("active") == True)

    def get_source_by_entity(self, entity_type):

        return self.spark.table("mdm_config.source_registry") \
            .filter(F.col("entity_type") == entity_type)