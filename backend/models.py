import os
import joblib
from config import MODEL_PATH


class FraudModel:

    def __init__(self):

        if os.path.exists(MODEL_PATH):
            self.model = joblib.load(MODEL_PATH)
        else:
            self.model = None

    def predict(self, amount):

        if self.model:

            prediction = self.model.predict([[amount]])[0]

            probability = self.model.predict_proba(
                [[amount]]
            )[0][1]

            return prediction, probability

        risk_score = min((amount / 100000) * 100, 100)

        prediction = 1 if risk_score > 60 else 0

        return prediction, risk_score / 100


fraud_model = FraudModel()