import joblib


class MLClassifier:
    def __init__(self, model_path="posture_model.joblib"):
        self.model = joblib.load(model_path)

    def classify(self, features):
        pred = self.model.predict([features])[0]
        return pred

