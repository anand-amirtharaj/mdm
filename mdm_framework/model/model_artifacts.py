import pickle


class ModelArtifacts:

    def save(self, model, path):

        with open(path, "wb") as f:
            pickle.dump(model, f)

    def load(self, path):

        with open(path, "rb") as f:
            return pickle.load(f)