import pandas as pd

def load_data(path="data/clean_dynamic_pricing.csv"):
    df = pd.read_csv(path)

    # drop nulls if any
    df = df.dropna()

    return df