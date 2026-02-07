import os, json
import numpy as np
import pandas as pd
import joblib
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import tensorflow as tf
from fastapi.responses import FileResponse
from fastapi import HTTPException


ART_DIR = "artifacts"


rf_model = joblib.load(os.path.join(ART_DIR, "rf_model.joblib"))
preprocessor = joblib.load(os.path.join(ART_DIR, "preprocessor.joblib"))
dl_model = tf.keras.models.load_model(os.path.join(ART_DIR, "dl_model.keras"))

def load_json(name: str):
    path = os.path.join(ART_DIR, name)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

kpis = load_json("kpis.json")
metrics = load_json("metrics.json")

app = FastAPI(title="StudentiProjekt API", version="1.0")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PredictRequest(BaseModel):
    Hours_Studied: float
    Attendance: float
    Parental_Involvement: str
    Access_to_Resources: str
    Extracurricular_Activities: str
    Sleep_Hours: float
    Previous_Scores: float
    Motivation_Level: str
    Internet_Access: str
    Tutoring_Sessions: float
    Family_Income: str
    Teacher_Quality: str
    School_Type: str
    Peer_Influence: str
    Physical_Activity: float
    Learning_Disabilities: str
    Parental_Education_Level: str
    Distance_from_Home: str
    Gender: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/kpis")
def get_kpis():
    return kpis

@app.get("/metrics")
def get_metrics():
    return metrics

@app.post("/predict")
def predict(req: PredictRequest):
    sample_df = pd.DataFrame([req.model_dump()])

    # RF (pipeline ima preprocessing)
    rf_pred = float(rf_model.predict(sample_df)[0])

    # DL (treba preprocessor)
    x = preprocessor.transform(sample_df)
    if hasattr(x, "toarray"):
        x = x.toarray()
    dl_pred = float(dl_model.predict(x, verbose=0)[0][0])

    # “clamp” u 0-100 da bude uredno za prikaz
    rf_pred = float(np.clip(rf_pred, 0, 100))
    dl_pred = float(np.clip(dl_pred, 0, 100))

    return {"rf_pred": rf_pred, "dl_pred": dl_pred}
@app.get("/plots")
def list_plots():
    files = sorted([f for f in os.listdir(ART_DIR) if f.lower().endswith(".png")])
    return {"plots": files}

@app.get("/plots/{filename}")
def get_plot(filename: str):
    path = os.path.join(ART_DIR, filename)
    if not filename.lower().endswith(".png") or not os.path.exists(path):
        raise HTTPException(status_code=404, detail="Plot not found")
    return FileResponse(path)
