import datetime


class ModelRegistry:

    def __init__(self):
        self.registry = {}

    def register(self, model, metrics):

        version = datetime.datetime.now().strftime("%Y%m%d%H%M%S")

        self.registry[version] = {
            "model": model,
            "metrics": metrics
        }

        return version

    def get_model(self, version):

        return self.registry.get(version, {}).get("model")