from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)

# Load trained Polynomial Regression model
model = joblib.load("models/salary_model.pkl")

@app.route("/")
def home():
    return "Polynomial Regression Salary Prediction API Running!"

@app.route("/predict", methods=["POST"])
def predict_salary():
    try:
        data = request.get_json()
        print("Received data:", data)

        # Create DataFrame (must match training columns exactly)
        df = pd.DataFrame([{
            "years_experience": float(data["years_experience"]),
            "country": data["country"],
            "employment_type": data["employment_type"],
            "remote_ratio": float(data["remote_ratio"]),
            "company_size": data["company_size"]
        }])

        # ✅ FINAL FIX: flatten prediction safely
        predicted_salary = model.predict(df).ravel()[0]

        return jsonify({
            "predicted_salary": round(float(predicted_salary), 2)
        })

    except Exception as e:
        print("BACKEND ERROR:", str(e))
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
