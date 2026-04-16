class PipelineTracker:

    def __init__(self):
        self.events = []

    def log_event(self, stage, status, metadata=None):

        self.events.append({
            "stage": stage,
            "status": status,
            "metadata": metadata
        })

    def get_events(self):
        return self.events