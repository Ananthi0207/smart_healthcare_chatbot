# import tensorflow as tf
# import numpy as np
# import joblib
# import os

# class ModelHandler:
#     def __init__(self):
#         self.model_path = 'models/model.h5'
#         if os.path.exists(self.model_path):
#             self.model = tf.keras.models.load_model(self.model_path)
#             self.scaler = joblib.load('models/scaler.pkl')
#             self.feature_names = joblib.load('models/feature_names.pkl')
#         else:
#             print("⚠️ Train model first: python train_dl.py")
    
#     def predict(self, symptoms):
#         symptom_vector = np.zeros(len(self.feature_names))
#         for symptom, value in symptoms.items():
#             if symptom in self.feature_names:
#                 idx = list(self.feature_names).index(symptom)
#                 symptom_vector[idx] = value
        
#         symptom_scaled = self.scaler.transform(symptom_vector.reshape(1, -1))
#         prediction = self.model.predict(symptom_scaled, verbose=0)
#         disease_idx = np.argmax(prediction)
#         confidence = prediction[0][disease_idx]
        
#         diseases = ['flu', 'cold', 'migraine', 'headache'] + ['disease_' + str(i) for i in range(37)]
#         return {
#             'disease': diseases[disease_idx],
#             'confidence': float(confidence * 100),
#             'probabilities': prediction[0].tolist()
#         }
import joblib
import numpy as np
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "models")

model = joblib.load(os.path.join(MODEL_DIR, "symptom_model.joblib"))
label_encoder = joblib.load(os.path.join(MODEL_DIR, "label_encoder.joblib"))
symptom_columns = joblib.load(os.path.join(MODEL_DIR, "symptom_columns.pkl"))

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z ]', ' ', text)
    return re.sub(r'\s+', ' ', text).strip()

def predict_disease(user_input):
    user_input = clean_text(user_input)
    vector = np.zeros(len(symptom_columns))
    matched = []

    for i, symptom in enumerate(symptom_columns):
        if symptom.replace("_", " ") in user_input:
            vector[i] = 1
            matched.append(symptom)

    if np.sum(vector) == 0:
        return {"error": "No recognizable symptoms found"}

    probs = model.predict_proba([vector])[0]
    top = np.argsort(probs)[::-1][:3]

    result = []
    for i in top:
        result.append({
            "disease": label_encoder.inverse_transform([i])[0],
            "confidence": round(probs[i] * 100, 2)
        })

    return {
        "matched_symptoms": matched,
        "predictions": result
    }
