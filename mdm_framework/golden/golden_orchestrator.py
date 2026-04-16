class GoldenOrchestrator:
    """
    Controls golden record creation pipeline.
    No business logic here.
    """

    def __init__(
        self,
        conflict_resolver,
        survivorship_engine,
        builder
    ):
        self.conflict_resolver = conflict_resolver
        self.survivorship_engine = survivorship_engine
        self.builder = builder

    def run(self, grouped_entities: list) -> list:

        golden_records = []

        for group in grouped_entities:

            resolved = self.conflict_resolver.resolve(group)

            if resolved["status"] == "EMPTY":
                continue

            record = self.builder.build(
                resolved_entity=resolved,
                survivorship_engine=self.survivorship_engine
            )

            golden_records.append(record)

        return golden_records