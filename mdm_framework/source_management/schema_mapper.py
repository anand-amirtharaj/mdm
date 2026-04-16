from pyspark.sql import functions as F


class SchemaMapper:

    def __init__(self, spark):
        self.spark = spark

    def map(self, df, source_system, entity_type):

        mapping_df = self.spark.table("mdm_config.source_entity_mapping") \
            .filter(
                (F.col("source_system") == source_system) &
                (F.col("entity_type") == entity_type) &
                (F.col("active") == True)
            )

        mappings = mapping_df.collect()

        for row in mappings:

            src = row["source_column"]
            tgt = row["canonical_column"]
            transform = row["transformation_type"]
            logic = row["transformation_logic"]

            if transform == "rename" and src in df.columns:
                df = df.withColumnRenamed(src, tgt)

            elif transform == "derive" and logic:
                df = df.withColumn(tgt, F.expr(logic))

            elif transform == "concat":
                cols = logic.split(",")
                df = df.withColumn(tgt, F.concat_ws(" ", *[F.col(c) for c in cols]))

        return df