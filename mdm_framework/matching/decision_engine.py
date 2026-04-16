class DecisionEngine:
    """
    Final decision maker for entity matching.
    Combines similarity + ML score + thresholds.
    """

    def __init__(self, threshold_config):
        self.threshold_config = threshold_config

    def decide(self, similarity_score: float, ml_score: float = 0.0) -> str:

        # weighted final score
        final_score = (0.7 * similarity_score) + (0.3 * ml_score)

        if final_score >= self.threshold_config.match_threshold:
            return "MATCH"

        if final_score >= self.threshold_config.weak_match_threshold:
            return "POSSIBLE_MATCH"

        return "NON_MATCH"