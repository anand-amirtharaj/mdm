from pyspark.sql import functions as F


class RawValidator:

    def validate(self, df):

        # Only structural checks

        if len(df.columns) == 0:
            raise Exception("Raw dataset has no columns")

        if df.count() == 0:
            raise Exception("Raw dataset is empty")

        # Must have source identifiers
        required = ["source_system", "source_id"]

        missing = [c for c in required if c not in df.columns]

        if missing:
            raise Exception(f"Missing required raw fields: {missing}")

        return df