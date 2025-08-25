import numpy as np
import matplotlib.pyplot as plt
import librosa

# Carregar áudio
y, sr = librosa.load("track1.wav")

plt.ion()
fig, ax = plt.subplots(figsize=(10, 6))

window_size = 1024
hop_size = 512
 
for i in range(0, len(y) - window_size, hop_size):
    chunk = y[i:i + window_size]
    D = np.abs(np.fft.rfft(chunk))
    DB = librosa.amplitude_to_db(D, ref=np.max)
    
    ax.clear()
    ax.plot(DB)
    ax.set_ylim(-80, 0)
    ax.set_title("Simulação de espectrograma em tempo real")
    ax.set_xlabel("Frequência")
    ax.set_ylabel("dB")
    plt.pause(0.01)
