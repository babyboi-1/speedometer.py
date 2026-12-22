import wave
import math
import struct
sample_rate = 44100
frequency = 1000
duration = 0.5
with wave.open("beep.wav", "w") as sound:
    sound.setnchannels(1)
    sound.setsampwidth(2)
    sound.setframerate(sample_rate)
    samples = []
    for i in range(int(sample_rate * duration)):
        value = int(
            12000 * math.sin(
                2 * math.pi * frequency * i / sample_rate
            )
        )
        samples.append(struct.pack("<h", value))
    sound.writeframes(b"".join(samples))
print("beep.wav created successfully!")
