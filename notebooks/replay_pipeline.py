from mdm_framework.pipeline.mdm_pipeline import MDMPipeline
from mdm_framework.pipeline.pipeline_context import PipelineContext


class ReplayPipeline:

    def __init__(self, spark, model_path):
        self.pipeline = MDMPipeline(spark, model_path)

    def replay(self, entity_type, date_range):

        context = PipelineContext()
        context.entity_type = entity_type
        context.run_type = "REPLAY"
        context.date_range = date_range

        return self.pipeline.run(context)