import os
import speech_recognition as sr
import pyttsx3
import whisper

# -------------------------------
# Add FFmpeg path manually
# -------------------------------
os.environ["PATH"] += os.pathsep + r"X:\ffmpeg-8.0-essentials_build\bin"

# -------------------------------
# Load Whisper model (small for speed, large for accuracy)
# -------------------------------
whisper_model = whisper.load_model("small")

# -------------------------------
# Initialize Text-to-Speech
# -------------------------------
engine = pyttsx3.init()

def listen_to_voice():
    """Capture audio from microphone and convert to text using Whisper"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Speak now...")
        r.adjust_for_ambient_noise(source)  # noise cancellation
        audio = r.listen(source)

    # Save temporary audio file
    with open("temp.wav", "wb") as f:
        f.write(audio.get_wav_data())

    # Transcribe using Whisper
    result = whisper_model.transcribe("temp.wav")
    return result["text"]

def speak_text(text: str):
    """Convert text to speech"""
    print(f"🗣 Speaking: {text}")
    engine.say(text)
    engine.runAndWait()
