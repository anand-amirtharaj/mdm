from mdm_framework.ingestion.ingestion_engine import IngestionEngine


def test_ingestion_runs(spark):

    engine = IngestionEngine(spark)

    df = spark.createDataFrame([
        ("CTMS_A", "1", "Test Site")
    ], ["source_system", "source_id", "site_name"])

    result = engine.process(df, "CTMS_A", "SITE")

    assert "source_system" in result.columns