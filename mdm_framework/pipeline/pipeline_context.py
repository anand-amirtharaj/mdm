class PipelineContext:

    def __init__(self):

        self.run_id = None
        self.entity_type = None

        self.data = {}
        self.configs = {}

        self.metrics = {}
        self.lineage = []