from pyspark.sql import functions as F


class PipelineConfig:

    def __init__(self, spark):
        self.spark = spark

    def load_pipeline_config(self):

        return self.spark.table("mdm_config.pipeline_config")

    def get_active_entities(self):

        return self.spark.table("mdm_config.entity_config") \
            .filter(F.col("active") == True)