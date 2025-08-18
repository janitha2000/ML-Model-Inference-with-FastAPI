from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

# Load model directly (not as a dict)
model = joblib.load("model.pkl")

@app.get("/")
def home():
    return {"message": "House Price Prediction API is running!"}

@app.post("/predict")
def predict(features: dict):
    # Convert input dictionary to DataFrame
    data = pd.DataFrame([features])
    prediction = model.predict(data)[0]
    return {"predicted_price": prediction}
