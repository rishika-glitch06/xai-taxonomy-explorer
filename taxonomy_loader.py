import pandas as pd

def load_taxonomy():
    df = pd.read_csv("data/xai_methods.csv")
    return df