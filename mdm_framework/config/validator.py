class ConfigValidationError(Exception):
    pass


class ConfigValidator:
    """
    Validates all MDM configuration tables before runtime execution
    """

    # -------------------------
    # MAIN ENTRY
    # -------------------------
    def validate_all(self, configs: dict):

        self.validate_blocking(configs.get("blocking_config"))
        self.validate_features(configs.get("feature_config"))
        self.validate_model(configs.get("model_config"))
        self.validate_threshold(configs.get("threshold_config"))
        self.validate_survivorship(configs.get("survivorship_config"))

    # -------------------------
    # BLOCKING CONFIG
    # -------------------------
    def validate_blocking(self, df):

        valid_types = ["exact", "prefix", "soundex", "geo", "hybrid"]

        invalid = df.filter(~df.block_type.isin(valid_types)).count()

        if invalid > 0:
            raise ConfigValidationError("Invalid block_type in blocking_config")

    # -------------------------
    # FEATURE CONFIG
    # -------------------------
    def validate_features(self, df):

        invalid_weights = df.filter(
            (df.weight < 0) | (df.weight > 1)
        ).count()

        if invalid_weights > 0:
            raise ConfigValidationError("Feature weights must be between 0 and 1")

    # -------------------------
    # MODEL CONFIG
    # -------------------------
    def validate_model(self, df):

        valid_models = ["xgboost", "lightgbm", "logistic", "deep"]

        invalid = df.filter(~df.model_type.isin(valid_models)).count()

        if invalid > 0:
            raise ConfigValidationError("Invalid model_type in model_config")

    # -------------------------
    # THRESHOLD CONFIG
    # -------------------------
    def validate_threshold(self, df):

        r = df.collect()[0]

        if not (0 <= r["reject_threshold"] <= r["review_threshold"] <= r["match_threshold"] <= 1):
            raise ConfigValidationError("Invalid threshold ordering")

    # -------------------------
    # SURVIVORSHIP CONFIG
    # -------------------------
    def validate_survivorship(self, df):

        valid_rules = [
            "latest",
            "source_priority",
            "highest_confidence",
            "non_null"
        ]

        invalid = df.filter(~df.rule.isin(valid_rules)).count()

        if invalid > 0:
            raise ConfigValidationError("Invalid survivorship rule")