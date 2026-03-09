import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np

fs = 44100  # Sample rate
seconds = 5  # Duration of recording

print("Recording... Speak into your microphone.")
myrecording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
sd.wait()  # Wait until recording is finished
print("Finished recording.")

write('output.wav', fs, myrecording)  # Save as WAV file 
print("Saved to output.wav")
