from pyspark.sql import functions as F


class ClusterEngine:
    """
    Converts match graph into clusters (connected components logic)
    """

    def build_clusters(self, edges_df):

        # Step 1: normalize edges (undirected graph)
        edges = edges_df.select(
            F.least("src", "dst").alias("u"),
            F.greatest("src", "dst").alias("v")
        ).distinct()

        # Step 2: iterative propagation (simplified distributed clustering)
        clusters = edges.withColumn("cluster_id", F.col("u"))

        changed = True

        while changed:

            updated = clusters.alias("c").join(
                edges.alias("e"),
                F.col("c.cluster_id") == F.col("e.u"),
                "left"
            ).select(
                F.col("e.v").alias("node"),
                F.least("c.cluster_id", "e.v").alias("cluster_id")
            )

            new_clusters = clusters.union(updated).dropDuplicates(["node", "cluster_id"])

            changed = new_clusters.count() != clusters.count()
            clusters = new_clusters

        return clusters