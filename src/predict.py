# src/predict.py
import pickle
import pandas as pd

with open("models/columns.pkl", "rb") as f:
    model_columns = list(pickle.load(f))


# 1. Load trained model
with open("models/model.pkl", "rb") as f:
    model = pickle.load(f)

# 2. New customer input (example)

data = {
    "tenure": [12],
    "MonthlyCharges": [70],
    "TotalCharges": [1000],
    
    # categorical columns (IMPORTANT ⚠️)
    "gender_Male": [1],
    "Partner_Yes": [0],
    "Dependents_Yes": [0],
    "PhoneService_Yes": [1],
    "InternetService_Fiber optic": [1],
    "OnlineSecurity_Yes": [0],
    "StreamingTV_Yes": [1]
}

df = pd.DataFrame(data)

# Align prediction features with the columns used during training.
df = df.reindex(columns=model_columns, fill_value=0)

# 3. Prediction
prediction = model.predict(df)
probability = model.predict_proba(df)

# 4. Output
print("Prediction (0=No Churn, 1=Churn):", prediction[0])
print("Churn Probability:", probability[0][1])