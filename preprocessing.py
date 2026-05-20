from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
#from pipeline.feature_engineering import FeatureEngineering
from sklearn.preprocessing import LabelEncoder
import pandas as pd
#from sklearn.preprocessing import StandardScaler
class Preprocessing:

    def __init__(self):
        self.le = LabelEncoder()
        self.service_le=LabelEncoder()

#scaler = StandardScaler()
#X = scaler.fit_transform(X)
    def assign_root_cause(self,row):

        scores = {
        "payment-service": row['error_rate'] * 2 + row['cpu_usage'] * 1.5,
        "inventory-service": row['response_time'] * 1.5 + row['memory_usage'] * 1.2,
        "order-service": row['network_latency'] * 1.5 + row['request_count'] / 50,
        "billing-service": row['error_rate'] * 2 + row['disk_usage'] * 1.3,
        "gateway-service": row['cpu_usage'] * 2,
        "search-service": row['response_time'] * 1.8,
        "recommendation-service": row['memory_usage'] * 2,
        "shipping-service": row['network_latency'] * 2,
        "fraud-detection-service": row['error_rate'] * 1.5,
        "analytics-service": row['request_count'] / 10,
        "logging-service": row['disk_usage'] * 1.8,
        "monitoring-service": row['response_time'] * 1.2,
        "auth-service": row['cpu_usage'] * 1.2,
        "user-service": row['memory_usage'] * 1.2,
        "cart-service": row['network_latency'] * 1.1,
        "email-service": row['error_rate'] * 1.1,
        "sms-service": row['request_count'] / 20,
        "profile-service": row['response_time'] * 1.1,
        "review-service": row['disk_usage'] * 1.2,
        "notification-service": 1
        }

        return max(scores, key=scores.get)
    
    def process(self, df): 
        if "service_name" in df.columns:
           df["service_name"]= self.service_le.fit_transform(df["service_name"])  # 🔥 MUST be this name
        df["root_cause"] = df.apply(self.assign_root_cause, axis=1)
       # df.to_csv("d/dataset1.csv", index=False)
        target = "root_cause"
        #fe = FeatureEngineering()
        #df = fe.transform(df)

        X = df.drop(columns=[target])
        y = df[target]

        y = self.le.fit_transform(y)

        self.columns = X.columns

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        return X_train, X_test, y_train, y_test