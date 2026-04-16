from mdm_framework.ingestion.source_registry import SourceRegistry
from mdm_framework.ingestion.standardizer import Standardizer
from mdm_framework.ingestion.ingestion_validator import IngestionValidator


class OnboardingEngine:

    def __init__(self, spark):

        self.spark = spark
        self.registry = SourceRegistry(spark)
        self.standardizer = Standardizer()
        self.validator = IngestionValidator()

    def run(self):

        sources = self.registry.get_active_sources()

        outputs = []

        for row in sources.collect():

            df = self.spark.table(row["landing_table"])

            df = df.withColumn("source_system", F.lit(row["source_system"]))
            df = df.withColumn("entity_type", F.lit(row["entity_type"]))

            df = self.standardizer.standardize(df)
            df = self.validator.validate(df)

            outputs.append(df)

        return outputs