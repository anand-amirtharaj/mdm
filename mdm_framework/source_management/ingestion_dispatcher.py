from mdm_framework.raw.raw_loader import RawLoader
from mdm_framework.ingestion.schema_mapper import SchemaMapper
from mdm_framework.ingestion.ingestion_engine import IngestionEngine
from mdm_framework.source_management.source_registry_manager import SourceRegistryManager


class IngestionDispatcher:

    def __init__(self, spark):

        self.spark = spark

        self.registry = SourceRegistryManager(spark)
        self.raw_loader = RawLoader(spark)
        self.engine = IngestionEngine(spark)

        # mapping config from config table or static dict
        self.schema_mapper = SchemaMapper(self._load_mapping_config())

    # -------------------------
    # MAIN ENTRY POINT
    # -------------------------
    def run(self):

        sources = self.registry.get_active_sources()

        results = []

        for src in sources.collect():

            # 1. LOAD RAW DATA
            raw_df = self.raw_loader.load_from_source({
                "source_system": src["source_system"],
                "entity_type": src["entity_type"],
                "format": src["format"],
                "path": src["landing_table"]
            })

            # 2. APPLY SCHEMA MAPPING
            mapped_df = self.schema_mapper.map(
                raw_df,
                src["entity_type"]
            )

            # 3. SEND TO INGESTION ENGINE
            processed_df = self.engine.process(mapped_df, src["entity_type"])

            results.append(processed_df)

        return results

    # -------------------------
    # LOAD MAPPING CONFIG
    # -------------------------
    def _load_mapping_config(self):

        # In production → this comes from Delta config table
        return {
            "SITE": {
                "site_name": "SITE_NM",
                "address": "ADDR",
                "city": "CITY",
                "state": "STATE",
                "country": "COUNTRY"
            },
            "INVESTIGATOR": {
                "first_name": "FNAME",
                "last_name": "LNAME",
                "email": "EMAIL"
            },
            "STUDY": {
                "study_code": "STDY_CD",
                "study_name": "STDY_NM"
            }
        }