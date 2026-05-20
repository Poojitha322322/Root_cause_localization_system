from xgboost import XGBClassifier

class XGBoostModel:

    def __init__(self):
        self.model = XGBClassifier(
            use_label_encoder=False,
            eval_metric='mlogloss',
            random_state=42
        )

    def train(self, X, y):
        self.model.fit(X, y)

    def predict(self, X):
        return self.model.predict(X)

    def predict_proba(self, X):
        return self.model.predict_proba(X)