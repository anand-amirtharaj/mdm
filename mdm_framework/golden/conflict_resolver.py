class ConflictResolver:
    """
    Resolves conflicts at entity level (not attribute level).
    """

    def resolve(self, grouped_records: list) -> dict:

        if not grouped_records:
            return {"status": "EMPTY", "record": None}

        if len(grouped_records) == 1:
            return {"status": "OK", "record": grouped_records[0]}

        # deterministic selection: highest confidence wins
        best = max(grouped_records, key=lambda x: x.get("confidence", 0))

        return {
            "status": "RESOLVED",
            "record": best
        }