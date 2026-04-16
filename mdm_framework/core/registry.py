class Registry:

    def __init__(self, spark):
        self.spark = spark

    # -----------------------
    # SOURCE SYSTEMS
    # -----------------------
    def get_sources(self):
        return self.spark.table("mdm_config.source_registry") \
            .filter("active = true")

    # -----------------------
    # CONFIG TABLES
    # -----------------------
    def get_config(self, table_name: str):
        return self.spark.table(f"mdm_config.{table_name}")

    def get_blocking_config(self):
        return self.get_config("blocking_config")

    def get_feature_config(self):
        return self.get_config("feature_config")

    def get_model_config(self):
        return self.get_config("model_config")

    def get_threshold_config(self):
        return self.get_config("threshold_config")

    def get_survivorship_config(self):
        return self.get_config("survivorship_config")

    def get_entity_config(self):
        return self.get_config("entity_config")