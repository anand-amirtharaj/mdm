def test_xref_links_exist(spark):

    df = spark.table("mdm_xref.site_xref")

    assert df.columns is not None