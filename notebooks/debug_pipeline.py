from mdm_framework.ingestion.ingestion_engine import IngestionEngine
from pyspark.sql import SparkSession


spark = SparkSession.builder.getOrCreate()

engine = IngestionEngine(spark)

df = spark.table("mdm_raw.ctms_site")

result = engine.process(df, "SITE")

display(result)