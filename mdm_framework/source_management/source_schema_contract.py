class SourceSchemaContract:

    REQUIRED_FIELDS = {
        "SITE": ["site_name", "address", "country", "source_id"],
        "INVESTIGATOR": ["first_name", "last_name", "email", "source_id"],
        "STUDY": ["study_code", "study_name", "source_id"]
    }

    def validate_schema(self, entity_type, df):

        required = self.REQUIRED_FIELDS.get(entity_type, [])

        missing = [c for c in required if c not in df.columns]

        if missing:
            raise Exception(f"Schema mismatch for {entity_type}: {missing}")

        return True