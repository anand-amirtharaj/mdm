from pyspark.sql import functions as F


class SourceValidator:

    def validate_source(self, df):

        if df.count() == 0:
            raise Exception("Source has no data")

        if "source_id" not in df.columns:
            raise Exception("Missing source_id")

        if "source_system" not in df.columns:
            raise Exception("Missing source_system")

        return True