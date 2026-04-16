class FeatureEngine:
    """
    Builds feature vectors for entity pair comparison.
    No scoring logic. No decisions.
    """

    def __init__(self, embedding_engine):
        self.embedding_engine = embedding_engine

    def build(self, record_a: dict, record_b: dict) -> dict:

        return {
            "name_sim": self._string_similarity(record_a.get("name"), record_b.get("name")),
            "city_sim": self._string_similarity(record_a.get("city"), record_b.get("city")),
            "embedding_sim": self._embedding_similarity(record_a, record_b),
        }

    def _string_similarity(self, a, b):
        if not a or not b:
            return 0.0
        a, b = a.lower().strip(), b.lower().strip()
        return 1.0 if a == b else 0.0

    def _embedding_similarity(self, a, b):
        vec_a = self.embedding_engine.encode(str(a))
        vec_b = self.embedding_engine.encode(str(b))
        return self._cosine(vec_a, vec_b)

    def _cosine(self, v1, v2):
        import numpy as np
        v1, v2 = np.array(v1), np.array(v2)
        return float(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2) + 1e-9))