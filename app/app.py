from flask import Flask, render_template, request
import pickle
import pandas as pd
from pathlib import Path

app = Flask(__name__)

# Load model files using paths relative to this file.
BASE_DIR = Path(__file__).resolve().parent
MODELS_DIR = BASE_DIR.parent / "models"
DATA_PATH = BASE_DIR.parent / "data" / "churn.csv"


def build_training_columns():
    """Rebuild feature columns with the same preprocessing used in training."""
    df = pd.read_csv(DATA_PATH)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df = df.dropna()
    df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})
    df = pd.get_dummies(df, drop_first=True)
    return df.drop("Churn", axis=1).columns.tolist()

with open(MODELS_DIR / "model.pkl", "rb") as f:
    model = pickle.load(f)

try:
    with open(MODELS_DIR / "columns.pkl", "rb") as f:
        cols = list(pickle.load(f))
except Exception:
    cols = build_training_columns()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    def as_int(name, default=0):
        value = request.form.get(name, "")
        try:
            return int(value)
        except (TypeError, ValueError):
            return default

    def as_float(name, default=0.0):
        value = request.form.get(name, "")
        try:
            return float(value)
        except (TypeError, ValueError):
            return default

    # get form data
    data = {
        "gender": [request.form.get("gender", "Female")],
        "SeniorCitizen": [as_int("SeniorCitizen", 0)],
        "Partner": [request.form.get("Partner", "No")],
        "Dependents": [request.form.get("Dependents", "No")],
        "tenure": [as_int("tenure", 0)],
        "PhoneService": [request.form.get("PhoneService", "Yes")],
        "InternetService": [request.form.get("InternetService", "No")],
        "MonthlyCharges": [as_float("MonthlyCharges", 0.0)],
        "TotalCharges": [as_float("TotalCharges", 0.0)]
    }

    df = pd.DataFrame(data)

    # preprocessing
    df = pd.get_dummies(df, drop_first=True)
    df = df.reindex(columns=cols, fill_value=0)

    # prediction
    pred = model.predict(df)[0]
    prob = model.predict_proba(df)[0][1]

    result = "Churn ❌" if pred == 1 else "No Churn ✅"

    return render_template("index.html", prediction=result, probability=round(prob, 2))

if __name__ == "__main__":
    app.run(debug=True)