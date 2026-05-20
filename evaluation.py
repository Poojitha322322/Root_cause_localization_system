"""from sklearn.metrics import accuracy_score

class Evaluation:

    def evaluate(self, models, X_test, y_test):

        results = {}

        for name, model in models.items():

            preds = model.predict(X_test)
            acc = accuracy_score(y_test, preds)

            results[name] = acc

        return results"""

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

class Evaluation:

    def evaluate(self, models, X_test, y_test):

        results = {}

        for name, model in models.items():

            y_pred = model.predict(X_test)

            results[name] = {
                "accuracy": accuracy_score(y_test, y_pred),
                "precision": precision_score(y_test, y_pred, average='weighted'),
                "recall": recall_score(y_test, y_pred, average='weighted'),
                "f1": f1_score(y_test, y_pred, average='weighted')
            }

        return results
    
    
    """for name, metrics in accuracies.items():

    st.markdown(f"### 🔹 {name}")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Accuracy", f"{metrics['accuracy']*100:.2f}%")
    col2.metric("Precision", f"{metrics['precision']*100:.2f}%")
    col3.metric("Recall", f"{metrics['recall']*100:.2f}%")
    col4.metric("F1 Score", f"{metrics['f1']*100:.2f}%")


    best_model_name = max(accuracies, key=accuracies.get)

    best_model_name = max(
    accuracies,
    key=lambda x: accuracies[x]['accuracy']
)"""