import numpy as np
import matplotlib.pyplot as plt
import librosa
import librosa.display

# 1. Carregar o arquivo de áudio
y, sr = librosa.load("track1.wav")  # sr = taxa de amostragem padrão

# 2. Calcular espectrograma usando STFT (Short-Time Fourier Transform)
D = np.abs(librosa.stft(y))

# 3. Converter amplitude para decibéis
DB = librosa.amplitude_to_db(D, ref=np.max)

# 4. Criar gráfico
plt.figure(figsize=(10, 6))
librosa.display.specshow(DB, sr=sr, x_axis='time', y_axis='log')
plt.colorbar(format="%+2.0f dB")
plt.title("Espectrograma")
plt.show()
