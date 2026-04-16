class SourceRouter:

    def route(self, source_df):

        return source_df.select(
            "source_system",
            "entity_type",
            "source_id",
            "attributes"
        )