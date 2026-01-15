from flask import Flask, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("final_cat_model.pkl")

FEATURE_COLUMNS = [
    'gender',
    'SeniorCitizen',
    'Partner',
    'Dependents',
    'tenure',
    'PhoneService',
    'MultipleLines',
    'OnlineSecurity',
    'OnlineBackup',
    'DeviceProtection',
    'TechSupport',
    'StreamingTV',
    'StreamingMovies',
    'Contract',
    'PaperlessBilling',
    'MonthlyCharges',
    'TotalCharges',
    'risk_score',
    'risk_category',
    'is_month_to_month',
    'is_electronic_check',
    'is_fiber_optic',
    'is_new_customer',
    'num_services',
    'PaymentMethod_Bank transfer (automatic)',
    'PaymentMethod_Credit card (automatic)',
    'PaymentMethod_Electronic check',
    'PaymentMethod_Mailed check'
]

YES_NO = {"Yes": 1, "No": 0}
GENDER = {"Female": 0, "Male": 1}
CONTRACT = {"Month-to-month": 0, "One year": 1, "Two year": 2}

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    row = dict.fromkeys(FEATURE_COLUMNS, 0)

    row["gender"] = GENDER[data["gender"]]
    row["SeniorCitizen"] = int(data["SeniorCitizen"])
    row["Partner"] = YES_NO[data["Partner"]]
    row["Dependents"] = YES_NO[data["Dependents"]]
    row["tenure"] = float(data["tenure"])
    row["PhoneService"] = YES_NO[data["PhoneService"]]
    row["MultipleLines"] = YES_NO[data["MultipleLines"]]
    row["OnlineSecurity"] = YES_NO[data["OnlineSecurity"]]
    row["OnlineBackup"] = YES_NO[data["OnlineBackup"]]
    row["DeviceProtection"] = YES_NO[data["DeviceProtection"]]
    row["TechSupport"] = YES_NO[data["TechSupport"]]
    row["StreamingTV"] = YES_NO[data["StreamingTV"]]
    row["StreamingMovies"] = YES_NO[data["StreamingMovies"]]
    row["Contract"] = CONTRACT[data["Contract"]]
    row["PaperlessBilling"] = YES_NO[data["PaperlessBilling"]]
    row["MonthlyCharges"] = float(data["MonthlyCharges"])
    row["TotalCharges"] = float(data["TotalCharges"])
    row["risk_score"] = float(data["risk_score"])
    score = float(data["risk_score"])
    if score < 30:
        row["risk_category"] = 0
    elif score < 60:
        row["risk_category"] = 1
    else:
        row["risk_category"] = 2
    row["is_month_to_month"] = int(data["is_month_to_month"])
    row["is_electronic_check"] = int(data["is_electronic_check"])
    row["is_fiber_optic"] = int(data["is_fiber_optic"])
    row["is_new_customer"] = int(data["is_new_customer"])
    row["num_services"] = int(data["num_services"])
    payment_col = f"PaymentMethod_{data['PaymentMethod']}"
    row[payment_col] = 1

    X = pd.DataFrame([row], columns=FEATURE_COLUMNS)

    prob = model.predict_proba(X)[0][1]
    pred = int(prob >= 0.43)

    return jsonify({
        "churn_probability": float(prob),
        "churn_class": pred
    })

if __name__ == "__main__":
    app.run(debug=True)
