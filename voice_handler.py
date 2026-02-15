import speech_recognition as sr
import io
import wave
import pyaudio

def process_voice(audio_file):
    r = sr.Recognizer()
    with sr.AudioFile(io.BytesIO(audio_file.read())) as source:
        audio = r.record(source)
    
    try:
        # Try Tamil first
        text = r.recognize_google(audio, language="ta-IN")
        return text
    except:
        try:
            # Fallback to English
            text = r.recognize_google(audio, language="en-IN")
            return text
        except:
            return "Speech recognition failed"
