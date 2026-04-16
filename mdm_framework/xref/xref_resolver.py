class XrefResolver:
    """
    Resolves mapping between source entities and canonical/golden entities.
    """

    def resolve(self, cluster: dict, canonical_map: dict) -> dict:

        source_id = cluster["source_id"]
        candidate_canonical = canonical_map.get(source_id)

        if not candidate_canonical:
            return {
                "status": "UNRESOLVED",
                "canonical_id": None
            }

        return {
            "status": "RESOLVED",
            "canonical_id": candidate_canonical
        }