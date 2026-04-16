import pytest
from pyspark.sql import SparkSession


@pytest.fixture(scope="session")
def spark():

    return SparkSession.builder \
        .appName("MDM_TESTS") \
        .getOrCreate()