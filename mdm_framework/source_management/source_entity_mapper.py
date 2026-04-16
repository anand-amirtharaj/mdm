from pyspark.sql import functions as F


class SourceEntityMapper:

    def map_fields(self, df, mapping_dict):

        """
        mapping_dict example:
        {
            "site_name": "SITE_NM",
            "address": "ADDR1"
        }
        """

        for canonical, source in mapping_dict.items():

            df = df.withColumnRenamed(source, canonical)

        return df