# this file contains the logic for api endpoint creation
from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import os
import pandas as pd

# insurance schema request model
class InsuranceRequest(BaseModel):
    age: int
    sex: str
    bmi: float
    children: int
    smoker: str
    region: str


# initialize the fastapi app

app = FastAPI()

# load the model
model_path = os.path.join("artifacts", "best_insurance_model.pkl")
with open(model_path, mode='rb') as f:
    model = pickle.load(f)


@app.get("/")
def root():
    return {"message": "Welcome to the Insurance Prediction API"}


@app.post("/predict")
def predict(request: InsuranceRequest):
    df = pd.DataFrame([request.model_dump()])
    prediction = model.predict(df)[0]
    return {"prediction charges": round(float(prediction), 2)}


