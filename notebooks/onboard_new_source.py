from mdm_framework.control_plane.register_source import RegisterSource
from mdm_framework.source_management.source_schema_contract import SourceSchemaContract


class OnboardNewSource:

    def __init__(self, spark):
        self.spark = spark
        self.registry = RegisterSource(spark)
        self.validator = SourceSchemaContract()

    def onboard(self, source_config, sample_df):

        # 1. REGISTER SOURCE
        self.registry.register(source_config)

        # 2. VALIDATE SCHEMA
        self.validator.validate_schema(
            source_config["entity_type"],
            sample_df
        )

        # 3. INITIALIZE RAW TABLE
        table_name = f"mdm_raw.{source_config['source_system'].lower()}_{source_config['entity_type'].lower()}"

        sample_df.write.mode("append").saveAsTable(table_name)

        return {
            "status": "ONBOARDED",
            "table": table_name
        }