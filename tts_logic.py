import pyttsx3

def speak_text(text):
    """
    Converts text to speech and plays it.
    """
    try:
        engine = pyttsx3.init()
        
        # Optional: Adjust rate and volume
        # rate = engine.getProperty('rate')
        # engine.setProperty('rate', rate - 20)
        # volume = engine.getProperty('volume')
        # engine.setProperty('volume', 1.0)

        print(f"Speaking: {text}")
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"TTS Error: {e}")

if __name__ == "__main__":
    speak_text("Hello, this is a test of the receptionist voice.")
