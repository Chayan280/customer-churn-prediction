import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df

def preprocess_data(df):
    # example cleaning
    df = df.dropna()

    # convert categorical to numeric
    df = pd.get_dummies(df, drop_first=True)

    return df