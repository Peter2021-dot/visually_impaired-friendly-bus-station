import serial
import pyaudio
import numpy as np

# Configure the serial port
ser = serial.Serial('COM12', 9600)  # Replace 'COM3' with your port

# Audio settings
sample_rate = 44100
p = pyaudio.PyAudio()

def play_tone(frequency):
    t = np.arange(0, 1.0, 1/sample_rate)
    audio_data = 0.5 * np.sin(2 * np.pi * frequency * t)
    stream.write(audio_data.astype(np.float32).tostring())

# Open audio stream
stream = p.open(rate=sample_rate, channels=1, format=pyaudio.paFloat32, output=True)

while True:
    if ser.in_waiting > 0:
        freq = int(ser.readline().strip())
        play_tone(freq)
