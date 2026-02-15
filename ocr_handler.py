import pytesseract
from PIL import Image
import io
import re

def process_image(image_file):
    image = Image.open(image_file)
    text = pytesseract.image_to_string(image, lang='tam+eng')
    
    # Extract symptoms from medical text
    symptoms = []
    text_lower = text.lower()
    
    symptom_patterns = {
        r'\b(bp|blood pressure).*?(\d+/\d+)': 'high_blood_pressure',
        r'\b(fever|temp).*?(\d+\.?\d*)': 'fever',
        r'\b(sugar|glucose).*?(\d+\.?\d*)': 'diabetes'
    }
    
    for pattern, symptom in symptom_patterns.items():
        if re.search(pattern, text_lower):
            symptoms.append(symptom)
    
    return text, symptoms
