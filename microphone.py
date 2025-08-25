# import numpy as np
# import matplotlib.pyplot as plt
# import sounddevice as sd
# import librosa
# import queue
# from matplotlib.animation import FuncAnimation

# # ===========================
# # Configurações do áudio
# # ===========================
# SAMPLE_RATE = 44100
# WINDOW_SIZE = 1024
# CHANNELS = 1
# DEVICE_ID = 2  # Substitua pelo seu microfone
# QUEUE = queue.Queue()
# HISTORY_LENGTH = 100  # Número de frames horizontais no espectrograma

# # ===========================
# # Callback de áudio
# # ===========================
# def audio_callback(indata, frames, time, status):
#     if status:
#         print(status)
#     QUEUE.put(indata[:, 0].copy())  # Mono

# # ===========================
# # Inicializar gráfico
# # ===========================
# plt.ion()
# fig, ax = plt.subplots(figsize=(12, 6))

# # Frequências
# freqs = np.fft.rfftfreq(WINDOW_SIZE, 1/SAMPLE_RATE)
# n_freqs = len(freqs)

# # Matriz para armazenar histórico do espectrograma
# spectrogram_data = np.zeros((n_freqs, HISTORY_LENGTH))

# # Plot inicial
# img = ax.imshow(spectrogram_data, origin='lower', aspect='auto',
#                 extent=[0, HISTORY_LENGTH, freqs[0], freqs[-1]],
#                 cmap='magma', vmin=-80, vmax=0)
# ax.set_ylim(20, 20000)
# ax.set_xlabel("Frames")
# ax.set_ylabel("Frequência (Hz)")
# ax.set_title("Espectrograma tipo waterfall em tempo real")
# fig.colorbar(img, ax=ax, format="%+2.0f dB")

# # ===========================
# # Função de atualização
# # ===========================
# def update(frame):
#     if not QUEUE.empty():
#         audio = QUEUE.get()
#         D = np.abs(np.fft.rfft(audio, n=WINDOW_SIZE))
#         DB = librosa.amplitude_to_db(D, ref=np.max)
#         # Shift esquerda e adicionar novo frame
#         global spectrogram_data
#         spectrogram_data = np.roll(spectrogram_data, -1, axis=1)
#         spectrogram_data[:, -1] = DB
#         img.set_data(spectrogram_data)
#     return [img]

# # ===========================
# # Iniciar stream de áudio
# # ===========================
# stream = sd.InputStream(device=DEVICE_ID,
#                         channels=CHANNELS,
#                         samplerate=SAMPLE_RATE,
#                         blocksize=WINDOW_SIZE,
#                         callback=audio_callback)
# stream.start()

# # ===========================
# # Animação
# # ===========================
# ani = FuncAnimation(fig, update, interval=30, blit=True, cache_frame_data=False)

# try:
#     plt.show()
# except KeyboardInterrupt:
#     print("Saindo...")
# finally:
#     stream.stop()
#     stream.close()




# Versão 2

import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd
import librosa
import queue

SAMPLE_RATE = 44100
WINDOW_SIZE = 1024
CHANNELS = 1
DEVICE_ID = 2
QUEUE = queue.Queue()
HISTORY_LENGTH = 100

# Callback apenas envia dados para a fila
def audio_callback(indata, frames, time, status):
    if status:
        print(status)
    QUEUE.put(indata[:, 0].copy())

# Inicializar gráfico
plt.ion()
fig, ax = plt.subplots(figsize=(12, 6))
freqs = np.fft.rfftfreq(WINDOW_SIZE, 1/SAMPLE_RATE)
n_freqs = len(freqs)
spectrogram_data = np.zeros((n_freqs, HISTORY_LENGTH))
img = ax.imshow(spectrogram_data, origin='lower', aspect='auto',
                extent=[0, HISTORY_LENGTH, freqs[0], freqs[-1]],
                cmap='magma', vmin=-80, vmax=0)
ax.set_ylim(20, 20000)
ax.set_xlabel("Frames")
ax.set_ylabel("Frequency (Hz)")
ax.set_title("Realtime Waterfall Spectrogram")
fig.colorbar(img, ax=ax, format="%+2.0f dB")

# Iniciar stream
stream = sd.InputStream(device=DEVICE_ID, channels=CHANNELS,
                        samplerate=SAMPLE_RATE, blocksize=WINDOW_SIZE,
                        callback=audio_callback)
stream.start()

try:
    print("Press Ctrl+C to leave...")
    while True:
        if not QUEUE.empty():
            audio = QUEUE.get()
            D = np.abs(np.fft.rfft(audio, n=WINDOW_SIZE))
            DB = librosa.amplitude_to_db(D, ref=np.max)
            spectrogram_data = np.roll(spectrogram_data, -1, axis=1)
            spectrogram_data[:, -1] = DB
            img.set_data(spectrogram_data)
            plt.pause(0.01)
except KeyboardInterrupt:
    print("leaving...")
finally:
    stream.stop()
    stream.close()

