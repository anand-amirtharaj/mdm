class ConfigResolver:
    """
    Transforms raw config tables into structured runtime configs
    """

    # -------------------------
    # BLOCKING CONFIG
    # -------------------------
    def resolve_blocking(self, df):

        return [
            {
                "entity_type": r["entity_type"],
                "block_type": r["block_type"],
                "columns": r["columns"],
                "params": r["params"],
                "priority": r.get("priority", 1)
            }
            for r in df.collect()
        ]

    # -------------------------
    # FEATURE CONFIG
    # -------------------------
    def resolve_features(self, df):

        return [
            {
                "feature_name": r["feature_name"],
                "feature_type": r["feature_type"],
                "weight": float(r["weight"])
            }
            for r in df.collect()
        ]

    # -------------------------
    # MODEL CONFIG
    # -------------------------
    def resolve_model(self, df):

        r = df.collect()[0]

        return {
            "model_type": r["model_type"],
            "model_name": r["model_name"],
            "threshold": float(r["threshold"])
        }

    # -------------------------
    # THRESHOLD CONFIG
    # -------------------------
    def resolve_threshold(self, df):

        r = df.collect()[0]

        return {
            "match": float(r["match_threshold"]),
            "review": float(r["review_threshold"]),
            "reject": float(r["reject_threshold"])
        }

    # -------------------------
    # SURVIVORSHIP CONFIG
    # -------------------------
    def resolve_survivorship(self, df):

        return [
            {
                "entity_type": r["entity_type"],
                "field": r["field"],
                "rule": r["rule"],
                "priority": r.get("priority", 1)
            }
            for r in df.collect()
        ]