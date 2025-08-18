# House Price Prediction API (FastAPI)

## 📌 Problem
Predict house prices using the **Boston Housing dataset**.

## ⚙️ Model
- Algorithm: Linear Regression
- Preprocessing: StandardScaler
- Saved as: `model.pkl`

## 🚀 API Endpoints
- `GET /` → Health check
- `POST /predict` → Predict house price
- `GET /model-info` → Model metadata

## 🔍 Example Request
POST `/predict`
```json
{
  "CRIM": 0.1,
  "ZN": 18.0,
  "INDUS": 2.3,
  "CHAS": 0.0,
  "NOX": 0.5,
  "RM": 6.0,
  "AGE": 65.0,
  "DIS": 4.0,
  "RAD": 1.0,
  "TAX": 300.0,
  "PTRATIO": 15.0,
  "B": 390.0,
  "LSTAT": 12.0
}
