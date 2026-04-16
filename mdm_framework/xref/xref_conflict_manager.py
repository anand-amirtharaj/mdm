class XrefConflictManager:
    """
    Handles conflicts when multiple canonical mappings exist.
    """

    def resolve_conflict(self, candidates: list) -> dict:

        if not candidates:
            return {"status": "NO_MAPPING", "canonical_id": None}

        if len(candidates) == 1:
            return {"status": "OK", "canonical_id": candidates[0]}

        # deterministic tie-break rule (can be config-driven later)
        best = sorted(candidates, key=lambda x: x.get("confidence", 0), reverse=True)[0]

        return {
            "status": "CONFLICT_RESOLVED",
            "canonical_id": best["id"]
        }