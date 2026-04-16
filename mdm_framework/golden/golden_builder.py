class GoldenBuilder:
    """
    Builds final golden record from resolved entity.
    No logic, only assembly.
    """

    def build(self, resolved_entity: dict, survivorship_engine) -> dict:

        record = resolved_entity["record"]

        return {
            "golden_id": record.get("canonical_id"),
            "name": record.get("name"),
            "city": record.get("city"),
            "entity_type": record.get("entity_type"),
            "source_ids": record.get("source_ids"),
            "created_at": record.get("created_at"),
            "updated_at": record.get("updated_at")
        }