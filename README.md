# Customer Churn Prediction

A Machine Learning-powered web application that predicts whether a telecom customer is likely to leave a service. The application uses Logistic Regression and a Flask-based interface to generate churn predictions and probability scores based on customer information.

## Project Overview

Customer churn is a major challenge for telecom businesses. Identifying customers who are likely to discontinue their services helps businesses take proactive retention measures.

This project uses historical customer data to train a classification model and provides a simple web interface where users can enter customer details and receive predictions.

## Key Features

- Predicts whether a customer is likely to churn.
- Calculates the probability of customer churn.
- Uses a trained Logistic Regression classification model.
- Processes numerical and categorical customer information.
- Applies one-hot encoding to categorical features.
- Maintains consistent feature columns during prediction.
- Provides an interactive Flask web interface.
- Deployed online using Render.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Model | Logistic Regression |
| Web Framework | Flask |
| Model Storage | Pickle |
| Frontend | HTML, CSS |
| Deployment | Render |
| Version Control | Git, GitHub |

## Machine Learning Workflow

1. **Data Collection:** Load the telecom customer churn dataset.
2. **Data Preprocessing:** Handle missing values and convert `TotalCharges` into numeric format.
3. **Feature Engineering:** Convert categorical variables into numerical features using one-hot encoding.
4. **Data Splitting:** Divide the dataset into training and testing sets.
5. **Model Training:** Train a Logistic Regression model.
6. **Model Evaluation:** Evaluate predictions using accuracy and classification metrics.
7. **Model Saving:** Save the trained model and feature columns using Pickle.
8. **Prediction:** Load the saved model and generate predictions through the Flask application.

## Project Structure

```text
Customer-Churn-Prediction/
│
├── app/
│   ├── app.py
│   └── templates/
│       └── index.html
│
├── data/
│   └── churn.csv
│
├── models/
│   ├── model.pkl
│   └── columns.pkl
│
├── notebooks/
│
├── src/
│   ├── data_preprocessing.py
│   ├── predict.py
│   └── train_model.py
│
├── .gitignore
├── Procfile
├── requirements.txt
└── README.md
```

## Model Information

- **Algorithm:** Logistic Regression
- **Problem Type:** Binary Classification
- **Target Variable:** Churn
- **Output Classes:**
  - `0` – No Churn
  - `1` – Churn
- **Prediction Output:** Churn classification and probability score.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Chayan280/customer-churn-prediction.git
cd customer-churn-prediction
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m flask --app app.app run
```

Open your browser:

```text
http://127.0.0.1:5000/
```

## Deployment

The Flask application is deployed on Render.

- **Platform:** Render
- **Runtime:** Python 3
- **Application Server:** Gunicorn
- **Start Command:**

```bash
gunicorn --chdir app app:app
```

**Live Demo:** Add your deployed Render URL here.

## Future Improvements

- Improve model performance through hyperparameter tuning.
- Compare Logistic Regression with Random Forest and other classification algorithms.
- Add more evaluation metrics such as Precision, Recall, F1-score and ROC-AUC.
- Improve the user interface and data visualization.
- Add customer retention recommendations based on prediction results.

## Author

**Chayan Patra**

MCA Graduate | Aspiring Data Analyst / Data Scientist

GitHub: [Chayan280](https://github.com/Chayan280)

---

*This project was developed to explore practical applications of machine learning in customer analytics and business decision-making.*