from pyspark.sql import functions as F


class SchemaProfiler:

    def profile(self, df):

        profile = {}

        for c in df.columns:

            profile[c] = {
                "null_count": df.filter(F.col(c).isNull()).count(),
                "distinct_count": df.select(c).distinct().count()
            }

        return profile