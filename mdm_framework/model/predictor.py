import numpy as np
from mdm_framework.model.feature_schema import FeatureSchema
from mdm_framework.model.model_artifacts import ModelArtifacts


class Predictor:

    def __init__(self, model_path):

        self.artifacts = ModelArtifacts()
        self.model = self.artifacts.load(model_path)
        self.schema = FeatureSchema()

    # -------------------------
    # SINGLE PREDICTION
    # -------------------------
    def predict(self, feature_dict):

        # Validate features
        self.schema.validate_dict(feature_dict)

        X = self._to_vector(feature_dict)

        prob = self.model.predict_proba([X])[0][1]

        return {
            "match_probability": float(prob),
            "prediction": "MATCH" if prob > 0.5 else "NO_MATCH"
        }

    # -------------------------
    # BATCH PREDICTION
    # -------------------------
    def predict_batch(self, df):

        self.schema.validate(df)

        features = df[self.schema.FEATURES].values

        probs = self.model.predict_proba(features)[:, 1]

        return [
            {
                "probability": float(p),
                "prediction": "MATCH" if p > 0.5 else "NO_MATCH"
            }
            for p in probs
        ]

    # -------------------------
    # FEATURE VECTOR BUILDER
    # -------------------------
    def _to_vector(self, feature_dict):

        return [feature_dict[f] for f in self.schema.FEATURES]