import wave
import math
import struct
import random

def generate_wave(filename, frequency, duration, volume=0.5, type='sine'):
    sample_rate = 44100
    n_samples = int(sample_rate * duration)
    
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1) # Mono
        wav_file.setsampwidth(2) # 2 bytes per sample
        wav_file.setframerate(sample_rate)
        
        for i in range(n_samples):
            t = i / sample_rate
            if type == 'sine':
                value = int(volume * 32767.0 * math.sin(2 * math.pi * frequency * t))
            elif type == 'square':
                value = int(volume * 32767.0 * (1.0 if math.sin(2 * math.pi * frequency * t) > 0 else -1.0))
            elif type == 'noise':
                value = int(volume * 32767.0 * (random.random() * 2 - 1))
            elif type == 'sawtooth':
                value = int(volume * 32767.0 * (2 * (t * frequency - math.floor(t * frequency + 0.5))))
            
            # Fade out at the end
            if i > n_samples - 1000:
                fade = (n_samples - i) / 1000
                value = int(value * fade)
                
            data = struct.pack('<h', value)
            wav_file.writeframesraw(data)

# 1. Money Sound (High pitch sine wave)
generate_wave(r"D:\ai\qq-restaurant\assets\money.wav", 880, 0.2, 0.5, 'sine')

# 2. Place Furniture (Low thump)
generate_wave(r"D:\ai\qq-restaurant\assets\place.wav", 200, 0.1, 0.8, 'square')

# 3. Cooking (Noise)
generate_wave(r"D:\ai\qq-restaurant\assets\cook.wav", 0, 1.0, 0.3, 'noise') # Frequency doesn't matter for noise

# 4. BGM (Simple melody loop - separate function for complex wave)
# For BGM, it's better to use a simple loop in JS with Tone.js or just a generated loop here.
# Let's generate a simple arpeggio loop for BGM.
def generate_bgm(filename):
    sample_rate = 44100
    bpm = 120
    beat_duration = 60 / bpm
    total_duration = beat_duration * 16 # 4 bars
    
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        
        notes = [261.63, 329.63, 392.00, 523.25, 392.00, 329.63, 261.63, 196.00] # C major arpeggio
        
        for i in range(int(sample_rate * total_duration)):
            t = i / sample_rate
            # Current note index based on time
            note_idx = int(t / (beat_duration / 2)) % len(notes)
            freq = notes[note_idx]
            
            value = int(0.3 * 32767.0 * math.sin(2 * math.pi * freq * t))
            data = struct.pack('<h', value)
            wav_file.writeframesraw(data)

generate_bgm(r"D:\ai\qq-restaurant\assets\bgm.wav")

print("Sound assets generated!")
