class SurvivorshipEngine:
    """
    Determines which attribute value survives in golden record creation.
    """

    def __init__(self, config=None):
        self.config = config or {}

    def resolve(self, records: list, field: str):

        if not records:
            return None

        # default rule: latest record wins (can be config-driven later)
        sorted_records = sorted(
            records,
            key=lambda x: x.get("updated_at", 0),
            reverse=True
        )

        return sorted_records[0].get(field)