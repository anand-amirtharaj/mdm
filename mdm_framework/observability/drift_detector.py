from pyspark.sql import functions as F


class DriftDetector:

    def detect_score_drift(self, current_df, baseline_df):

        current_mean = current_df.select(F.avg("final_score")).collect()[0][0]
        baseline_mean = baseline_df.select(F.avg("final_score")).collect()[0][0]

        drift = abs(current_mean - baseline_mean)

        return {
            "drift_score": drift,
            "drift_flag": drift > 0.1
        }

    def detect_feature_drift(self, current_df, baseline_df, feature):

        cur = current_df.select(F.avg(feature)).collect()[0][0]
        base = baseline_df.select(F.avg(feature)).collect()[0][0]

        return abs(cur - base)