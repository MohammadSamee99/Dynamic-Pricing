from fastapi import FastAPI
from src.predict import predict_price

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Dynamic Pricing API Running"}

@app.post("/predict")
def predict(data: dict):
    price = predict_price(data)
    return {"optimal_price": price}