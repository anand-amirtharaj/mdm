from mdm_framework.pipeline.pipeline_config import PipelineConfig
from mdm_framework.pipeline.pipeline_executor import PipelineExecutor

from mdm_framework.ingestion.ingestion_engine import IngestionEngine
from mdm_framework.features.feature_engine import FeatureEngine
from mdm_framework.matching.matching_orchestrator import MatchingOrchestrator
from mdm_framework.clustering.cluster_engine import ClusterEngine
from mdm_framework.golden.golden_orchestrator import GoldenOrchestrator

from mdm_framework.observability.lineage_tracker import LineageTracker


class MDMPipeline:

    def __init__(self, spark, model_path):

        self.spark = spark

        self.config = PipelineConfig(spark)
        self.executor = PipelineExecutor()

        self.ingestion = IngestionEngine(spark)
        self.features = FeatureEngine()
        self.matching = MatchingOrchestrator(model_path)
        self.clustering = ClusterEngine()
        self.golden = GoldenOrchestrator()

        self.lineage = LineageTracker()

    # -------------------------
    # MAIN PIPELINE RUN
    # -------------------------
    def run(self, context):

        # 1. INGESTION
        raw_data = self.executor.execute(
            lambda ctx: self.ingestion.run(),
            context,
            "INGESTION"
        )

        context.data["raw"] = raw_data

        # 2. FEATURE ENGINEERING
        features = self.executor.execute(
            lambda ctx: self.features.build_features(raw_data),
            context,
            "FEATURES"
        )

        context.data["features"] = features

        # 3. MATCHING
        matches = self.executor.execute(
            lambda ctx: self.matching.run(features, thresholds={
                "match": 0.85,
                "review": 0.65,
                "reject": 0.0
            }),
            context,
            "MATCHING"
        )

        context.data["matches"] = matches

        # 4. CLUSTERING
        clusters = self.executor.execute(
            lambda ctx: self.clustering.build_clusters(matches),
            context,
            "CLUSTERING"
        )

        context.data["clusters"] = clusters

        # 5. GOLDEN RECORD
        golden = self.executor.execute(
            lambda ctx: self.golden.run(clusters, {
                "CTMS_A": 3,
                "CTMS_B": 2,
                "CTMS_C": 1
            }),
            context,
            "GOLDEN"
        )

        context.data["golden"] = golden

        # 6. LINEAGE
        lineage = self.lineage.build_lineage_trace(golden)

        context.lineage.append(lineage)

        return golden