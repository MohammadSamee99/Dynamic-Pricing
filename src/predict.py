import pickle
import pandas as pd
from src.features import feature_engineering

# load model
model = pickle.load(open("models/price_model.pkl", "rb"))

def predict_price(input_data: dict):

    df = pd.DataFrame([input_data])

    # match training feature pipeline
    df = pd.get_dummies(df)

    # ensure missing columns are aligned (safe fix)
    model_features = model.feature_names_in_

    for col in model_features:
        if col not in df.columns:
            df[col] = 0

    df = df[model_features]

    prediction = model.predict(df)[0]

    return round(prediction, 2)