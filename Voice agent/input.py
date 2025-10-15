import sounddevice as sd
from scipy.io.wavfile import write

# ✅ Set your input (mic) and output (speaker) device IDs
# Input device: 1 → Microphone (Realtek(R) Audio)
# Output device: 3 → Speakers (Realtek(R) Audio)
sd.default.device = [1, 3]

def record_audio(filename="input.wav", duration=5, fs=16000):
    print("🎙️ Recording... Speak now!")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    write(filename, fs, audio)
    print(f"✅ Recording saved as {filename}")

record_audio("input.wav", duration=5)
