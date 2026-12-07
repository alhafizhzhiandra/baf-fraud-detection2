from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI(title="BAF Fraud Detection API")

artifact = joblib.load("baf_fraud_model.joblib")
model = artifact["model"]
threshold = artifact["threshold"]
model_name = artifact["model_name"]
model_version = artifact["model_version"]

API_KEY = "rahasia-bank-123"

class PredictRequest(BaseModel):
    features: list[float] 

@app.post("/predict")
def predict(req: PredictRequest, x_api_key: str = Header(..., alias="x-api-key")):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    
    if len(req.features) != model.n_features_in_:
        raise HTTPException(status_code=400, detail=f"Jumlah fitur salah. Harus berisi {model.n_features_in_} angka.")
    
    input_df = pd.DataFrame([req.features])
    prob = float(model.predict_proba(input_df)[0][1])
    
    return {
        "model_name": model_name,
        "model_version": model_version,
        "fraud_score": prob,
        "is_fraud": bool(prob >= threshold),
        "threshold": threshold
    }
