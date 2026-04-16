from mdm_framework.xref.xref_orchestrator import XrefOrchestrator
from pyspark.sql import SparkSession


spark = SparkSession.builder.getOrCreate()

orchestrator = XrefOrchestrator()

df = spark.table("mdm_cluster.site_clusters")

result = orchestrator.run("SITE", df)

display(result)