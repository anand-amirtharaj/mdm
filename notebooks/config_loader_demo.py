from mdm_framework.utils.config_loader import ConfigLoader
from pyspark.sql import SparkSession


spark = SparkSession.builder.getOrCreate()

loader = ConfigLoader(spark)

blocking_config = loader.load("blocking_config")

display(blocking_config)