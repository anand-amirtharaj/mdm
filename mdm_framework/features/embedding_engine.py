from pyspark.sql import functions as F


class EmbeddingEngine:
    """
    Generates embedding-based similarity signals
    (for names, addresses, study descriptions)
    """

    def cosine_similarity(self, vec_a, vec_b):

        return F.expr(f"""
            dot_product({vec_a}, {vec_b}) /
            (norm({vec_a}) * norm({vec_b}))
        """)

    def text_embedding_placeholder(self, col_name):
        """
        Placeholder for external embedding model (OpenAI / HF / Databricks model)
        """

        return F.col(col_name).cast("string")