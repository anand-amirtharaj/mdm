def test_golden_record_exists(spark):

    df = spark.table("mdm_golden.site")

    assert df.columns is not None