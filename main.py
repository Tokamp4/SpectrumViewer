import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd
import librosa

# Configurações
SAMPLE_RATE = 44100  # Hz
WINDOW_SIZE = 1024   # tamanho da janela FFT
OVERLAP = 512

# Cria figura
plt.ion()
fig, ax = plt.subplots(figsize=(10, 6))

# Função para atualizar gráfico
def update_plot(indata, frames, time, status):
    if status:
        print(status)
    
    # Converte para mono se necessário
    audio = indata[:, 0] if indata.ndim > 1 else indata
    
    # FFT
    D = np.abs(np.fft.rfft(audio, n=WINDOW_SIZE))
    DB = librosa.amplitude_to_db(D, ref=np.max)
    
    ax.clear()
    ax.plot(DB)
    ax.set_ylim(-80, 0)
    ax.set_title("Espectrograma em tempo real")
    ax.set_xlabel("Frequência")
    ax.set_ylabel("dB")
    plt.pause(0.001)

# Inicia stream de áudio
with sd.InputStream(channels=1, callback=update_plot,
                    samplerate=SAMPLE_RATE, blocksize=WINDOW_SIZE):
    print("Pressione Ctrl+C para sair...")
    while True:
        plt.pause(0.1)
