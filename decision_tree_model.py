from sklearn.tree import DecisionTreeClassifier

class DecisionTreeModel:

    def __init__(self):
        self.model = DecisionTreeClassifier(random_state=42)

    def train(self, X, y):
        self.model.fit(X, y)

    def predict(self, X):
        return self.model.predict(X)

    def predict_proba(self, X):
        return self.model.predict_proba(X)