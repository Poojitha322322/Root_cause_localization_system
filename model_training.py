from models.decision_tree_model import DecisionTreeModel
from models.random_forest_model import RandomForestModel
from models.xgboost_model import XGBoostModel

class ModelTrainer:

    def train(self, X, y):

        dt = DecisionTreeModel()
        rf = RandomForestModel()
        xgb = XGBoostModel()

        dt.train(X, y)
        rf.train(X, y)
        xgb.train(X, y)

        models = {
            "decision_tree": dt,
            "random_forest": rf,
            "xgboost": xgb
        }

        return models