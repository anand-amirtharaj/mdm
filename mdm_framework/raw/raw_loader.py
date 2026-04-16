from pyspark.sql import SparkSession
from mdm_framework.raw.raw_writer import RawWriter
from mdm_framework.raw.raw_validator import RawValidator
from mdm_framework.raw.raw_metadata_tracker import RawMetadataTracker


class RawLoader:

    def __init__(self, spark: SparkSession):

        self.spark = spark
        self.writer = RawWriter()
        self.validator = RawValidator()
        self.metadata = RawMetadataTracker()

    # -------------------------
    # MAIN ENTRY POINT
    # -------------------------
    def load_from_source(self, source_config):

        """
        source_config example:
        {
            "source_system": "CTMS_A",
            "entity_type": "SITE",
            "format": "delta",
            "path": "s3://bucket/ctms_a/site/"
        }
        """

        # 1. READ FROM SOURCE
        df = self._read_source(source_config)

        # 2. ENRICH MINIMAL METADATA
        df = df.withColumn("source_system", F.lit(source_config["source_system"]))
        df = df.withColumn("entity_type", F.lit(source_config["entity_type"]))

        # 3. VALIDATE RAW STRUCTURE
        df = self.validator.validate(df)

        # 4. ADD METADATA TRACKING
        df = self.metadata.enrich(df)

        # 5. WRITE TO RAW LAYER
        table_name = f"{source_config['source_system'].lower()}_{source_config['entity_type'].lower()}"

        return self.writer.write(df, table_name)

    # -------------------------
    # SOURCE READER
    # -------------------------
    def _read_source(self, source_config):

        format_type = source_config.get("format", "delta")
        path = source_config.get("path")

        if format_type == "delta":

            return self.spark.read.format("delta").load(path)

        elif format_type == "csv":

            return self.spark.read.option("header", True).csv(path)

        elif format_type == "parquet":

            return self.spark.read.parquet(path)

        else:

            raise Exception(f"Unsupported format: {format_type}")