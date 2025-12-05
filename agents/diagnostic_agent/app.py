from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
from pathlib import Path

app = FastAPI()

script_dir = Path(__file__).parent
model_path = script_dir / "model" / "diagnostic_xgb.pkl"

model = joblib.load(model_path)

class Features(BaseModel):
    data: list

@app.post("/predict")
def predict(features: Features):
    pred = model.predict_proba(np.array([features.data]))[0][1]
    return {"risk_score": float(pred)}
