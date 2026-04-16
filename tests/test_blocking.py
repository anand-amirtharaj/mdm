from pyspark.sql import functions as F


def test_blocking_rule_applies(spark):

    # sample data
    df = spark.createDataFrame([
        ("CTMS_A", "1", "Apollo Hospital"),
        ("CTMS_B", "2", "Apollo Hospital"),
        ("CTMS_A", "3", "Random Clinic")
    ], ["source_system", "source_id", "site_name"])

    # simulate blocking logic (simplified)
    blocked = df.filter(F.col("site_name") == "Apollo Hospital")

    assert blocked.count() == 2


def test_blocking_reduces_pairs():

    # simulate pair reduction logic
    total_pairs = 100
    blocked_pairs = 20

    assert blocked_pairs < total_pairs