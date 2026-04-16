class SimilarityEngine:
    """
    Converts feature vectors into a single similarity score.
    """

    def compute(self, features: dict) -> float:

        return (
            0.5 * features.get("name_sim", 0) +
            0.3 * features.get("city_sim", 0) +
            0.2 * features.get("embedding_sim", 0)
        )