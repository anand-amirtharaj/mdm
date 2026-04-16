class PipelineState:

    def __init__(self):
        self.current_stage = "INIT"
        self.history = []

    def update(self, stage: str, metadata=None):

        self.current_stage = stage

        self.history.append({
            "stage": stage,
            "metadata": metadata
        })

    def get_history(self):
        return self.history