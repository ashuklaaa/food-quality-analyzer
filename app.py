print("APP STARTED")

from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np
import pandas as pd
import os

app = Flask(__name__)
CORS(app)  # 🔥 IMPORTANT for Firebase/frontend connection

# 🔹 Load model safely
MODEL_PATH = "shelf_life_model.pkl"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Model file not found. Upload .pkl file!")

model = joblib.load(MODEL_PATH)


# 🔹 Home route (for testing)
@app.route('/')
def home():
    return "API is running successfully!"


# 🔹 Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        # Validate input
        if not data:
            return jsonify({"error": "No input data provided"}), 400

        gas = float(data.get('gas_level', 0))
        temp = float(data.get('temperature', 0))
        humidity = float(data.get('humidity', 0))

        # 🔹 Freshness calculation
        freshness = 100 - (0.05 * gas + 0.8 * temp + 0.3 * humidity)
        freshness = max(0, min(100, freshness))

        # 🔹 Status classification
        if freshness > 80:
            status = "Fresh"
        elif freshness > 50:
            status = "Moderate"
        else:
            status = "Spoiled"

        # 🔹 ML Prediction
        features = np.array([[gas, temp, humidity]])
        shelf_life = float(model.predict(features)[0])

        # 🔹 Save live data
        log_data = pd.DataFrame([{
            "gas_level": gas,
            "temperature": temp,
            "humidity": humidity,
            "freshness_score": freshness,
            "status": status,
            "predicted_shelf_life": shelf_life
        }])

        file_path = "live_data.csv"

        if not os.path.exists(file_path):
            log_data.to_csv(file_path, index=False)
        else:
            log_data.to_csv(file_path, mode='a', header=False, index=False)

        # 🔹 Response
        return jsonify({
            "freshness_score": round(freshness, 2),
            "status": status,
            "shelf_life_hours": round(shelf_life, 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# 🔹 Entry point (Render uses gunicorn, this is fallback)
if __name__ == "__main__":
    app.run(debug=True)