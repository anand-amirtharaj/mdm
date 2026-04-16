class BaseXrefBuilder:
    """
    Base class for all entity-specific xref builders.
    """

    def build(self, record: dict, resolved: dict) -> dict:

        return {
            "source_id": record["source_id"],
            "canonical_id": resolved["canonical_id"],
            "entity_type": record.get("entity_type"),
            "status": resolved["status"]
        }