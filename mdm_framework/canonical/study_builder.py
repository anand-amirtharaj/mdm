from pyspark.sql import functions as F


class StudyBuilder:
    """
    Builds canonical STUDY entity
    """

    def build(self, df):

        return df.select(
            F.col("source_system").alias("source_system"),
            F.col("source_id").alias("source_id"),

            F.col("study_id"),

            F.upper(F.col("study_code")).alias("study_code"),
            F.lower(F.col("study_name")).alias("study_name"),

            F.col("phase"),
            F.col("therapeutic_area"),

            F.col("start_date"),
            F.col("end_date"),

            F.col("sponsor"),

            F.current_timestamp().alias("ingested_at")
        )