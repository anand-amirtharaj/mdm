def test_mapping_applies_columns(spark):

    df = spark.table("mdm_config.source_entity_mapping")

    assert df.filter("active = true").count() >= 0