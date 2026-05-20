from sklearn.ensemble import RandomForestClassifier

class RandomForestModel:

    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=10,max_depth=5)

    def train(self, X, y):
        self.model.fit(X, y)

    def predict(self, X):
        return self.model.predict(X)