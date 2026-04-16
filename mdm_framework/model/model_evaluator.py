from sklearn.metrics import precision_score, recall_score, f1_score


class ModelEvaluator:

    def evaluate(self, model, X_test, y_test):

        preds = model.predict(X_test)

        return {
            "precision": precision_score(y_test, preds),
            "recall": recall_score(y_test, preds),
            "f1": f1_score(y_test, preds)
        }