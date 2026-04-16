class ModelEngine:
    """
    ML-based match probability estimator.
    """

    def __init__(self, model=None):
        self.model = model

    def predict(self, features: dict) -> float:

        if self.model is None:
            return 0.0

        return float(self.model.predict_proba([list(features.values())])[0][1])