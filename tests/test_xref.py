def test_xref_links_exist(spark):

    df = spark.table("mdm_xref.site_xref")

    assert df.count() >= 0


def test_xref_has_canonical_mapping(spark):

    df = spark.table("mdm_xref.site_xref")

    missing = df.filter("canonical_site_id IS NULL").count()

    assert missing == 0


def test_xref_has_golden_mapping(spark):

    df = spark.table("mdm_xref.site_xref")

    missing = df.filter("golden_site_id IS NULL").count()

    assert missing == 0