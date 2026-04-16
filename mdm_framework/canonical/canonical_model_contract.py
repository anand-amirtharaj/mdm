class CanonicalModelContract:
    """
    Defines required schema rules for canonical entities
    """

    SITE_REQUIRED_FIELDS = [
        "site_id", "site_name", "country"
    ]

    INVESTIGATOR_REQUIRED_FIELDS = [
        "investigator_id", "first_name", "last_name"
    ]

    STUDY_REQUIRED_FIELDS = [
        "study_id", "study_code"
    ]

    def validate_schema(self, df, entity_type: str):

        cols = df.columns

        if entity_type == "SITE":
            missing = [c for c in self.SITE_REQUIRED_FIELDS if c not in cols]

        elif entity_type == "INVESTIGATOR":
            missing = [c for c in self.INVESTIGATOR_REQUIRED_FIELDS if c not in cols]

        elif entity_type == "STUDY":
            missing = [c for c in self.STUDY_REQUIRED_FIELDS if c not in cols]

        else:
            raise Exception("Unknown entity type")

        if missing:
            raise Exception(f"Canonical schema missing fields: {missing}")

        return True