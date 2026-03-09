import sounddevice as sd
from scipy.io.wavfile import write
import whisper
import numpy as np
import os

# Add ffmpeg to PATH
ffmpeg_path = r"C:\Users\bahri\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.0.1-full_build\bin"
os.environ["PATH"] += os.pathsep + ffmpeg_path

# Configuration
FS = 44100  # Sample rate
SECONDS = 5  # Duration of recording
FILENAME = "receptionist_input.wav"

print("Loading Whisper model...")
MODEL = whisper.load_model("base")

def record_audio(filename, duration, fs):
    print(f"Recording for {duration} seconds... Speak now!")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()  # Wait until recording is finished
    write(filename, fs, recording)
    print(f"Recording saved to {filename}")

def transcribe_audio(filename):
    print("Transcribing...")
    result = MODEL.transcribe(filename)
    return result["text"]
 
import tts_logic
import sys
import requests
from datetime import datetime

# n8n Webhook URL
N8N_WEBHOOK_URL = "http://localhost:5678/webhook-test/8f4c793c-4a16-4bf5-9446-4583b3ada9c7"

def get_response_from_n8n(transcription):
    """Send transcription to n8n and get AI response."""
    print("Sending transcription to n8n and waiting for response...")
    payload = {
        "transcription": transcription,
        "timestamp": datetime.now().isoformat(),
    }
    try:
        # Increased timeout to 60s since n8n will process AI now
        r = requests.post(N8N_WEBHOOK_URL, json=payload, timeout=60)
        r.raise_for_status()
        
        # Try to parse the response from n8n
        try:
            data = r.json()
            if isinstance(data, list) and len(data) > 0:
                data = data[0] # n8n often returns lists of items
            
            # If it's a dict, try to get the first value of the response
            if isinstance(data, dict):
                if "response" in data:
                    response_text = data["response"]
                elif "text" in data:
                    response_text = data["text"]
                elif len(data) > 0:
                    # Just grab whatever the first value in the object is
                    response_text = str(next(iter(data.values())))
                else:
                    response_text = str(data)
            else:
                response_text = str(data)
            
            return str(response_text)
        except ValueError:
            # If it's not JSON, return the raw text
            return r.text.strip()
            
    except Exception as e:
        print(f"\n--- n8n Error: {e} ---")
        return "I'm sorry, I encountered an error connecting to my brain."

def main():
    # Fix for Windows console unicode issues
    sys.stdout.reconfigure(encoding='utf-8')

    # 1. Record Audio
    record_audio(FILENAME, SECONDS, FS)
    
    # 2. Transcribe Audio
    if os.path.exists(FILENAME):
        text = transcribe_audio(FILENAME)
        print("\n--- Transcription ---")
        print(text)
        
        # 3. Get AI Response from n8n
        response = get_response_from_n8n(text)
        print(f"\n--- n8n Response: {response} ---")
        print("---------------------")

        # 4. Speak Response
        tts_logic.speak_text(response)
    else:
        print("Error: Audio file not found.")
    
if __name__ == "__main__":
    main()
    
