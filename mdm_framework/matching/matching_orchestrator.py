class MatchingOrchestrator:
    """
    Orchestrates full matching pipeline.
    No business logic here.
    """

    def __init__(
        self,
        feature_engine,
        similarity_engine,
        model_engine,
        decision_engine
    ):
        self.feature_engine = feature_engine
        self.similarity_engine = similarity_engine
        self.model_engine = model_engine
        self.decision_engine = decision_engine

    def run(self, record_a: dict, record_b: dict) -> dict:

        features = self.feature_engine.build(record_a, record_b)

        similarity_score = self.similarity_engine.compute(features)

        ml_score = self.model_engine.predict(features)

        decision = self.decision_engine.decide(similarity_score, ml_score)

        return {
            "features": features,
            "similarity_score": similarity_score,
            "ml_score": ml_score,
            "decision": decision
        }