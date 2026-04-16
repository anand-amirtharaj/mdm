import re


class StringUtils:

    def normalize(self, text):

        if text is None:
            return None

        text = text.lower().strip()
        text = re.sub(r"[^a-z0-9\\s]", "", text)
        text = re.sub(r"\\s+", " ", text)

        return text

    def remove_noise_words(self, text):

        noise = ["hospital", "clinic", "center", "institute"]

        for n in noise:
            text = text.replace(n, "")

        return text.strip()