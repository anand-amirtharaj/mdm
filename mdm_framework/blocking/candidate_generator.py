class CandidateGenerator:
    """
    Wrapper around BlockingEngine for pipeline use
    """

    def __init__(self, blocking_engine):
        self.blocking_engine = blocking_engine

    def run(self, df, blocking_rules):

        return self.blocking_engine.generate_candidates(
            df,
            blocking_rules
        )