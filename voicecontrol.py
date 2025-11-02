import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
import serial
import time

# --- Connect to Arduino ---
arduino = serial.Serial('COM5', 9600)  # change COM port if needed
time.sleep(2)
print("✅ Connected to Arduino")

recognizer = sr.Recognizer()

def record_audio(filename="temp.wav", duration=3, fs=44100):
    """Record short audio clip"""
    print("🎙️ Listening... Speak your command (left, right, center)")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    write(filename, fs, audio)
    print("🎧 Recorded!")
    return filename

while True:
    try:
        # Record your voice
        filename = record_audio()

        # Recognize speech from file
        with sr.AudioFile(filename) as source:
            audio_data = recognizer.record(source)
            command = recognizer.recognize_google(audio_data).lower()
            print("You said:", command)

        # Send command to Arduino
        if "left" in command:
            arduino.write(b"left\n")
            print("🔄 Servo -> LEFT")
        elif "right" in command:
            arduino.write(b"right\n")
            print("🔄 Servo -> RIGHT")
        elif "center" in command or "middle" in command:
            arduino.write(b"center\n")
            print("🎯 Servo -> CENTER")
        else:
            print("❌ Command not recognized")

    except KeyboardInterrupt:
        print("\n🛑 Exiting program")
        break
    except Exception as e:
        print("⚠️ Error:", e)
