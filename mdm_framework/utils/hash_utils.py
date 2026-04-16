import hashlib


class HashUtils:

    def generate_hash(self, *fields):

        combined = "||".join([str(f).lower().strip() for f in fields])

        return hashlib.sha256(combined.encode()).hexdigest()

    def short_hash(self, value):

        return hashlib.md5(str(value).encode()).hexdigest()