class BlockingStrategies:
    """
    Defines reusable CTMS-safe blocking patterns
    """

    @staticmethod
    def name_block():
        return {
            "block_type": "prefix",
            "columns": ["first_name", "last_name"],
            "params": {"length": 3}
        }

    @staticmethod
    def geo_block():
        return {
            "block_type": "geo",
            "columns": ["lat", "lon"],
            "params": {"distance_km": 10}
        }

    @staticmethod
    def id_block():
        return {
            "block_type": "exact",
            "columns": ["source_id"],
            "params": {}
        }

    @staticmethod
    def phonetic_block():
        return {
            "block_type": "soundex",
            "columns": ["last_name"],
            "params": {}
        }