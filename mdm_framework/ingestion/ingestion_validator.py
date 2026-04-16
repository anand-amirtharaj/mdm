from pyspark.sql import functions as F


class IngestionValidator:

    def validate(self, df):

        # Must have identity
        if df.filter(F.col("source_id").isNull()).count() > 0:
            raise Exception("source_id missing in ingestion")

        # Must have entity type
        if df.filter(F.col("entity_type").isNull()).count() > 0:
            raise Exception("entity_type missing in ingestion")

        # Basic CTMS sanity checks
        suspicious = df.filter(
            (F.length("first_name") < 2) |
            (F.length("last_name") < 2)
        ).count()

        if suspicious > 0:
            print("WARNING: suspicious name patterns detected")

        return df