import pickle
import numpy as np
from sklearn.ensemble import GradientBoostingClassifier


class ModelTrainer:

    def __init__(self):
        self.model = GradientBoostingClassifier()

    def train(self, X_train, y_train):

        self.model.fit(X_train, y_train)
        return self.model

    def save_model(self, model, path):

        with open(path, "wb") as f:
            pickle.dump(model, f)