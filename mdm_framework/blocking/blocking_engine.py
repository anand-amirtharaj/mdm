from pyspark.sql import functions as F


class BlockingEngine:
    """
    Main entry point for generating candidate pairs
    using config-driven blocking strategies.
    """

    def __init__(self, spark):
        self.spark = spark

    def generate_candidates(self, df, blocking_rules):

        all_candidates = None

        for rule in blocking_rules:

            block_type = rule["block_type"]
            cols = rule["columns"]
            params = rule.get("params", {})

            temp = self._self_join(df)

            if block_type == "exact":
                condition = self._exact(cols)

            elif block_type == "prefix":
                condition = self._prefix(cols, params)

            elif block_type == "soundex":
                condition = self._soundex(cols)

            elif block_type == "geo":
                condition = self._geo(cols, params)

            else:
                continue

            temp = temp.filter(condition & (F.col("a.source_id") < F.col("b.source_id")))

            all_candidates = temp if all_candidates is None else all_candidates.union(temp)

        return all_candidates.dropDuplicates()

    # -------------------------
    # JOIN BASE
    # -------------------------

    def _self_join(self, df):
        return df.alias("a").join(df.alias("b"))

    # -------------------------
    # EXACT BLOCKING
    # -------------------------

    def _exact(self, cols):
        return self._combine([
            F.col(f"a.{c}") == F.col(f"b.{c}") for c in cols
        ])

    # -------------------------
    # PREFIX BLOCKING
    # -------------------------

    def _prefix(self, cols, params):
        length = int(params.get("length", 3))

        return self._combine([
            F.substring(F.col(f"a.{c}"), 1, length) ==
            F.substring(F.col(f"b.{c}"), 1, length)
            for c in cols
        ])

    # -------------------------
    # SOUNDEX BLOCKING
    # -------------------------

    def _soundex(self, cols):
        return self._combine([
            F.soundex(F.col(f"a.{c}")) ==
            F.soundex(F.col(f"b.{c}"))
            for c in cols
        ])

    # -------------------------
    # GEO BLOCKING
    # -------------------------

    def _geo(self, cols, params):
        threshold = float(params.get("distance_km", 10))

        return (
            (F.col("a.lat").isNotNull()) &
            (F.col("b.lat").isNotNull()) &
            (
                F.expr(f"""
                    6371 * acos(
                        cos(radians(a.lat)) *
                        cos(radians(b.lat)) *
                        cos(radians(b.lon) - radians(a.lon)) +
                        sin(radians(a.lat)) *
                        sin(radians(b.lat))
                    ) <= {threshold}
                """)
            )
        )

    # -------------------------
    # UTILITY
    # -------------------------

    def _combine(self, conditions):
        if not conditions:
            return F.lit(True)

        expr = conditions[0]
        for c in conditions[1:]:
            expr = expr & c

        return expr