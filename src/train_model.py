import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# 1. Load Data
df = pd.read_csv("data/churn.csv")

# 2. Cleaning (EDA se uthaya hua logic)
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df = df.dropna()
df["Churn"] = df["Churn"].map({"Yes":1, "No":0})

# 3. Convert categorical → numeric
df = pd.get_dummies(df, drop_first=True)

# 4. Split features & target
X = df.drop("Churn", axis=1)
y = df["Churn"]

# 5. Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6. Model training
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# 7. Prediction
y_pred = model.predict(X_test)

# 8. Evaluation
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# 9. Save model
with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)

# Save as plain list for cross-version compatibility.
with open("models/columns.pkl", "wb") as f:
    pickle.dump(list(X.columns), f)

print("\nModel saved successfully ✅")