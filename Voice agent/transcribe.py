import whisper

# Load the Whisper model (choose based on speed vs accuracy)
model = whisper.load_model("medium")

# Transcribe your audio file
result = model.transcribe("input.wav")

# Print the recognized text
print("🗣️ Transcribed Text:", result["text"])

# Optional — save the result to a text file
with open("transcription.txt", "w") as f:
    f.write(result["text"])
print("✅ Transcription saved to transcription.txt")
