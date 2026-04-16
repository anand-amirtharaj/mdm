from sklearn.ensemble import GradientBoostingClassifier
import joblib


class TrainModel:

    def __init__(self):
        self.model = GradientBoostingClassifier()

    def train(self, X, y):

        self.model.fit(X, y)

        return self.model

    def save(self, model, path):

        joblib.dump(model, path)

    def load_data(self, df):

        features = [
            "fn_sim",
            "ln_sim",
            "geo_distance",
            "email_match"
        ]

        X = df[features]
        y = df["label"]

        return X, y