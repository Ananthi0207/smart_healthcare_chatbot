from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime
import joblib
import pandas as pd
import numpy as np
import re

# Import your modules
from ocr_handler import extract_text_from_image
from tamil_translator import translate_tamil_to_english

app = Flask(__name__)

# =========================
# LOAD MODEL
# =========================
print("🔍 Loading ML models...")

symptom_model = joblib.load("models/symptom_model.joblib")
label_encoder = joblib.load("models/label_encoder.joblib")
symptom_columns = joblib.load("models/symptom_columns.pkl")

print("✅ Models Loaded Successfully")

# =========================
# DATABASE
# =========================
def init_db():
    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symptoms TEXT,
            disease TEXT,
            confidence REAL,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_history(symptoms, disease, confidence):
    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO history (symptoms, disease, confidence, timestamp) VALUES (?, ?, ?, ?)",
        (symptoms, disease, confidence, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

# =========================
# EMERGENCY
# =========================
EMERGENCY_KEYWORDS = [
    "chest pain",
    "breathing difficulty",
    "unconscious",
    "stroke",
    "heart attack",
    "severe bleeding"
]

# =========================
# TEXT PROCESSING
# =========================
def normalize_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    return text

def extract_symptoms(sentence):
    sentence = normalize_text(sentence)
    detected = []

    for symptom in symptom_columns:
        clean_symptom = symptom.replace("_", " ").lower()
        if clean_symptom in sentence:
            detected.append(symptom)

    return detected

# =========================
# PREDICTION
# =========================
def predict_top3(sentence):

    # Translate Tamil to English automatically
    sentence = translate_tamil_to_english(sentence)

    detected_symptoms = extract_symptoms(sentence)

    if not detected_symptoms:
        return []

    input_vector = pd.DataFrame(
        [[0] * len(symptom_columns)],
        columns=symptom_columns
    )

    for symptom in detected_symptoms:
        input_vector.loc[0, symptom] = 1

    probabilities = symptom_model.predict_proba(input_vector)[0]
    top3_idx = np.argsort(probabilities)[-3:][::-1]

    results = []
    for idx in top3_idx:
        disease = label_encoder.inverse_transform([idx])[0]
        confidence = round(probabilities[idx] * 100, 2)

        results.append({
            "disease": disease,
            "confidence": confidence
        })

    return results

# =========================
# ROUTES
# =========================
@app.route("/")
def index():
    return render_template("index.html")

# TEXT PREDICTION
@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    user_input = data["symptoms"]

    # Emergency check
    for keyword in EMERGENCY_KEYWORDS:
        if keyword in user_input.lower():
            return jsonify({
                "emergency": True,
                "message": "⚠ EMERGENCY DETECTED! Call 108 immediately."
            })

    predictions = predict_top3(user_input)

    if not predictions:
        return jsonify({"error": "No matching symptoms detected."})

    save_history(
        user_input,
        predictions[0]["disease"],
        predictions[0]["confidence"]
    )

    return jsonify({
        "emergency": False,
        "top_predictions": predictions
    })

# IMAGE OCR PREDICTION
@app.route("/upload_image", methods=["POST"])
def upload_image():

    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"})

    image = request.files["image"]

    extracted_text = extract_text_from_image(image)

    predictions = predict_top3(extracted_text)

    return jsonify({
        "extracted_text": extracted_text,
        "top_predictions": predictions
    })

# HISTORY
@app.route("/history")
def history():
    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM history ORDER BY timestamp DESC LIMIT 20")
    records = cursor.fetchall()
    conn.close()

    return jsonify([{
        "symptoms": r[1],
        "disease": r[2],
        "confidence": r[3],
        "timestamp": r[4]
    } for r in records])

# =========================
# START
# =========================
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
