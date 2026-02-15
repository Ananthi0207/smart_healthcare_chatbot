import json
import joblib
import re
from utils import speech_dict

def translate_tamil_input(tamil_text):
    """Convert Tamil input to English symptoms"""
    with open("utils/speech_dict.json") as f:
        symptom_map = json.load(f)
    
    words = re.findall(r'\w+', tamil_text)
    english_symptoms = []
    
    for word in words:
        for tamil_term, symptoms in symptom_map.items():
            if tamil_term in word:
                english_symptoms.extend(symptoms)
    
    return tamil_text, list(set(english_symptoms))

def translate_to_tamil(predictions):
    """Translate predictions to Tamil"""
    with open("utils/disease_info_tamil.json") as f:
        tamil_info = json.load(f)
    
    tamil_predictions = []
    for pred in predictions:
        disease_tamil = tamil_info.get(pred["disease"], {}).get("name", pred["disease"])
        tamil_predictions.append({
            **pred,
            "disease_tamil": disease_tamil
        })
    return tamil_predictions
