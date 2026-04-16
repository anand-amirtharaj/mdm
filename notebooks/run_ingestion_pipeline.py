from mdm_framework.ingestion.ingestion_dispatcher import IngestionDispatcher
from pyspark.sql import SparkSession


spark = SparkSession.builder.getOrCreate()

dispatcher = IngestionDispatcher(spark)

result = dispatcher.run()

display(result)