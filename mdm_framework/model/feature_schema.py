class FeatureSchema:

    FEATURES = [
        "fn_sim",
        "ln_sim",
        "geo_distance",
        "country_match",
        "city_prefix_match",
        "site_lev"
    ]

    def validate(self, df):

        missing = [f for f in self.FEATURES if f not in df.columns]

        if missing:
            raise Exception(f"Missing features: {missing}")

        return True

    # ✔ ADD THIS (needed for predictor.py)
    def validate_dict(self, feature_dict):

        missing = [f for f in self.FEATURES if f not in feature_dict]

        if missing:
            raise Exception(f"Missing features in dict: {missing}")

        return True