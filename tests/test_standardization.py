from mdm_framework.ingestion.standardization_engine import StandardizationEngine


def test_lowercase_standardization(spark):

    engine = StandardizationEngine(spark)

    df = spark.createDataFrame([
        ("CTMS_A", "1", "  Apollo  ")
    ], ["source_system", "source_id", "site_name"])

    result = engine.apply(df, "SITE")

    assert result.select("site_name").collect()[0][0].islower()