from pyspark.sql import functions as F


class GraphBuilder:
    """
    Builds edge list for clustering from matched pairs
    """

    def build_edges(self, matched_df):

        return matched_df.select(
            F.col("a.source_id").alias("src"),
            F.col("b.source_id").alias("dst"),
            F.col("match_score"),
            F.col("match_type")
        )