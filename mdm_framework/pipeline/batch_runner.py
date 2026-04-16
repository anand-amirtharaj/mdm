from mdm_framework.pipeline.pipeline_context import PipelineContext


class BatchRunner:

    def __init__(self, orchestrator):

        self.orchestrator = orchestrator

    def run_batch(self, entity_type):

        context = PipelineContext()
        context.entity_type = entity_type

        return self.orchestrator.run(context)