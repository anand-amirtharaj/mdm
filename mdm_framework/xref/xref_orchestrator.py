class XrefOrchestrator:
    """
    Controls full XREF pipeline.
    """

    def __init__(
        self,
        resolver,
        conflict_manager,
        builder,
        writer
    ):
        self.resolver = resolver
        self.conflict_manager = conflict_manager
        self.builder = builder
        self.writer = writer

    def run(self, clusters: list, canonical_map: dict, table_name: str):

        xref_records = []

        for cluster in clusters:

            resolved = self.resolver.resolve(cluster, canonical_map)

            # handle conflicts if needed
            if isinstance(resolved, list):
                resolved = self.conflict_manager.resolve_conflict(resolved)

            record = self.builder.build(cluster, resolved)

            xref_records.append(record)

        self.writer.write(xref_records, table_name)

        return {
            "status": "SUCCESS",
            "count": len(xref_records)
        }