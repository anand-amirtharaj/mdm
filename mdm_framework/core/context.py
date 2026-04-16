class MDMContext:
    """
    Holds runtime state for a single MDM execution
    """

    def __init__(self):
        self.run_id = None
        self.entity_type = None
        self.source_systems = []

        self.configs = {}
        self.dataframes = {}

        self.metrics = {}
        self.stage = "INIT"