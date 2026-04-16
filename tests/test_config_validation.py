def test_source_registry_not_empty(spark):

    df = spark.table("mdm_config.source_registry")

    assert df.count() > 0, "Source registry is empty"


def test_mapping_has_required_fields(spark):

    df = spark.table("mdm_config.source_entity_mapping")

    required = ["source_system", "entity_type", "source_column", "canonical_column"]

    for col in required:
        assert col in df.columns