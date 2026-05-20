import pandas as pd

class Predictor:

    def predict(self, model, input_data, columns, encoder):

        # Convert input to DataFrame
        df = pd.DataFrame([input_data], columns=columns)

        # Prediction
        pred = model.predict(df)[0]

        # Decode label
        try:
            result = encoder.inverse_transform([pred])[0]
        except:
            result = "Unknown Service"

        return result