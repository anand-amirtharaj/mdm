from mdm_framework.pipeline.mdm_pipeline import MdmPipeline


def test_full_pipeline_runs(spark):

    pipeline = MdmPipeline(spark)

    result = pipeline.run()

    assert result is not None