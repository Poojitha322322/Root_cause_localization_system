import pandas as pd

class DataLoader:
    def load(self, file):
        try:
            df=pd.read_csv(file,encoding='utf-8')
        except:
            df=pd.read_csv(file,encoding='latin1')
        print(df["root_cause"].head())
        print(df["root_cause"].dtype)
        return df