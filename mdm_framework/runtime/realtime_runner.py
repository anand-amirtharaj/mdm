from mdm_framework.features.feature_engine import FeatureEngine
from mdm_framework.model.predictor import Predictor
from mdm_framework.matching.rule_engine import RuleEngine
from mdm_framework.matching.scoring_engine import ScoringEngine
from mdm_framework.matching.decision_engine import DecisionEngine


class RealtimeRunner:

    def __init__(self, model_path):

        self.features = FeatureEngine()
        self.predictor = Predictor(model_path)
        self.rules = RuleEngine()
        self.scoring = ScoringEngine()
        self.decision = DecisionEngine()

    # -------------------------
    # SINGLE RECORD ENTRY
    # -------------------------
    def run(self, record, thresholds):

        # 1. FEATURE GENERATION (lightweight)
        feature_vector = self.features.build_single(record)

        # 2. ML PREDICTION
        ml_result = self.predictor.predict(feature_vector)

        record.update({
            "ml_score": ml_result["match_probability"]
        })

        # 3. RULE SCORE
        rule_df = self.rules.apply_rules_to_record(record)

        # 4. FINAL SCORE
        record["final_score"] = (
            record["ml_score"] * 0.6 +
            rule_df["rule_score"] * 0.4
        )

        # 5. DECISION
        if record["final_score"] >= thresholds["match"]:
            decision = "MATCH"
        elif record["final_score"] >= thresholds["review"]:
            decision = "REVIEW"
        else:
            decision = "REJECT"

        record["decision"] = decision

        return record