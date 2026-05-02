import pandas as pd

def feature_engineering(df: pd.DataFrame):

    # Convert categorical variables
    df = pd.get_dummies(df, columns=[
        "category",
        "season",
        "customer_segment"
    ], drop_first=True)

    # Feature creation
    df["price_diff"] = df["competitor_price"] - df["current_price"]
    df["inventory_pressure"] = df["demand"] / (df["inventory"] + 1)

    # Final features
    X = df.drop(["optimal_price"], axis=1)
    y = df["optimal_price"]

    return X, y