from mdm_framework.pipeline.mdm_pipeline import MDMPipeline
from mdm_framework.pipeline.pipeline_context import PipelineContext
from pyspark.sql import SparkSession


spark = SparkSession.builder.getOrCreate()

pipeline = MDMPipeline(
    spark=spark,
    model_path="models/mdm_model_v1"
)

context = PipelineContext()
context.run_id = "manual_run_001"

output = pipeline.run(context)

display(output)