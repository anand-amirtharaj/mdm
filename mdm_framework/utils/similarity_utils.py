from difflib import SequenceMatcher


class SimilarityUtils:

    def jaccard(self, a, b):

        set_a = set(str(a).split())
        set_b = set(str(b).split())

        return len(set_a & set_b) / len(set_a | set_b)

    def sequence_match(self, a, b):

        return SequenceMatcher(None, str(a), str(b)).ratio()