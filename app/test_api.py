"""# app/test_api.py
import requests

url = "http://127.0.0.1:8000/rag_query"
payload = {"query": "What is the duration of the AI course?"}

response = requests.post(url, json=payload)

print("Status Code:", response.status_code)
print("Response JSON:", response.json())"""

"""import requests
from app.speech_utils import listen_to_voice, speak_text

url = "http://127.0.0.1:8000/query/"

# 1. Take voice input
query = listen_to_voice()
print("🗣 You said:", query)

# 2. Send query to RAG backend
response = requests.post(url, json={"query": query})
data = response.json()

# 3. Get bot reply
bot_reply = data.get("reply", "Sorry, I didn't understand.")
print("🤖 Bot:", bot_reply)

# 4. Speak reply
speak_text(bot_reply)"""

"""import requests
import sounddevice as sd
import numpy as np
import whisper
import pyttsx3

# FastAPI backend endpoint
API_URL = "http://127.0.0.1:8000/chat"

# Load Whisper model (base for speed, medium/large for accuracy)
model = whisper.load_model("base")

# Initialize TTS engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)  # speaking speed
engine.setProperty("volume", 1.0)

def record_audio(duration=5, fs=16000):
    print("🎤 Speak now...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype=np.float32)
    sd.wait()
    return np.squeeze(recording)

def transcribe_audio(audio):
    result = model.transcribe(audio, fp16=False)
    return result["text"]

def speak_text(text):
    print(f"🗣 Speaking: {text}")
    engine.say(text)
    engine.runAndWait()

def chat_with_backend(user_input):
    try:
        response = requests.post(API_URL, json={"query": user_input})
        if response.status_code == 200:
            return response.json().get("reply", "⚠️ No reply from backend")
        else:
            return f"⚠️ Error: {response.status_code}"
    except Exception as e:
        return f"⚠️ Backend not reachable: {e}"

def main():
    audio = record_audio()
    text = transcribe_audio(audio)
    print(f"📝 You said: {text}")

    # Send to backend chatbot
    bot_reply = chat_with_backend(text)
    print(f"🤖 Bot Reply: {bot_reply}")

    # Speak the bot reply
    speak_text(bot_reply)

if __name__ == "__main__":
    main()
"""

import requests

url = "http://127.0.0.1:8000/rag_query"

data = {"query": "which is the best course in jetking for freshers?"}

response = requests.post(url, json=data)  # ✅ POST request
print(response.status_code, response.json())
