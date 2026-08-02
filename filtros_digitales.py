import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt
from scipy.fft import fft, fftfreq

# ==========================================
# 1. Definición de la señal de entrada
# ==========================================
fs = 1000.0       # Frecuencia de muestreo (Hz)
t = np.arange(0, 1.0, 1.0/fs)  # Vector de tiempo (1 segundo)

# Señal compuesta: Frecuencia baja (10 Hz) + Frecuencia alta (50 Hz)
f1 = 10.0
f2 = 50.0
signal_clean = np.sin(2 * np.pi * f1 * t) + 0.5 * np.sin(2 * np.pi * f2 * t)

# Añadir ruido blanco aleatorio
np.random.seed(42)
noise = 0.5 * np.random.normal(size=t.shape)
signal_noisy = signal_clean + noise

# ==========================================
# 2. Diseño de los filtros (Butterworth IIR)
# ==========================================
def butter_lowpass(cutoff, fs, order=5):
    nyq = 0.5 * fs
    normal_cutoff = cutoff / nyq
    b, a = butter(order, normal_cutoff, btype='low', analog=False)
    return b, a

def butter_highpass(cutoff, fs, order=5):
    nyq = 0.5 * fs
    normal_cutoff = cutoff / nyq
    b, a = butter(order, normal_cutoff, btype='high', analog=False)
    return b, a

def butter_bandpass(lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order, [low, high], btype='band', analog=False)
    return b, a

# Definición de frecuencias de corte
cutoff_lp = 20.0             # Pasa bajos: deja pasar < 20 Hz (conserva 10 Hz)
cutoff_hp = 30.0             # Pasa altos: deja pasar > 30 Hz (conserva 50 Hz y ruido alto)
lowcut_bp, highcut_bp = 40.0, 60.0 # Pasa bandas: entre 40 y 60 Hz (conserva solo 50 Hz)

# Obtener coeficientes
b_lp, a_lp = butter_lowpass(cutoff_lp, fs)
b_hp, a_hp = butter_highpass(cutoff_hp, fs)
b_bp, a_bp = butter_bandpass(lowcut_bp, highcut_bp, fs)

# ==========================================
# 3. Aplicación de los filtros a la señal
# ==========================================
# Se usa filtfilt para evitar el desfase (fase cero)
filtered_lp = filtfilt(b_lp, a_lp, signal_noisy)
filtered_hp = filtfilt(b_hp, a_hp, signal_noisy)
filtered_bp = filtfilt(b_bp, a_bp, signal_noisy)

# ==========================================
# 4. Análisis en el dominio de la frecuencia (FFT)
# ==========================================
N = len(t)
yf_noisy = fft(signal_noisy)
yf_lp = fft(filtered_lp)
yf_hp = fft(filtered_hp)
yf_bp = fft(filtered_bp)
xf = fftfreq(N, 1/fs)[:N//2]

# ==========================================
# 5. Visualización de los resultados
# ==========================================
plt.figure(figsize=(15, 12))

# Dominio del Tiempo
plt.subplot(4, 2, 1)
plt.plot(t, signal_noisy, label='Señal con ruido')
plt.plot(t, signal_clean, 'k--', label='Señal original', alpha=0.7)
plt.title('Señal Original + Ruido (Dominio del Tiempo)')
plt.xlabel('Tiempo [s]')
plt.ylabel('Amplitud')
plt.legend()

plt.subplot(4, 2, 3)
plt.plot(t, filtered_lp, 'g', label='Filtro Pasa Bajos (< 20 Hz)')
plt.title('Señal Filtrada - Pasa Bajos')
plt.xlabel('Tiempo [s]')
plt.ylabel('Amplitud')
plt.legend()

plt.subplot(4, 2, 5)
plt.plot(t, filtered_hp, 'r', label='Filtro Pasa Altos (> 30 Hz)')
plt.title('Señal Filtrada - Pasa Altos')
plt.xlabel('Tiempo [s]')
plt.ylabel('Amplitud')
plt.legend()

plt.subplot(4, 2, 7)
plt.plot(t, filtered_bp, 'm', label='Filtro Pasa Bandas (40-60 Hz)')
plt.title('Señal Filtrada - Pasa Bandas')
plt.xlabel('Tiempo [s]')
plt.ylabel('Amplitud')
plt.legend()

# Dominio de la Frecuencia
def plot_fft(ax, xf, yf, title, color):
    ax.plot(xf, 2.0/N * np.abs(yf[0:N//2]), color)
    ax.set_title(title)
    ax.set_xlabel('Frecuencia [Hz]')
    ax.set_ylabel('Magnitud')
    ax.set_xlim(0, 100)
    ax.grid()

ax2 = plt.subplot(4, 2, 2)
plot_fft(ax2, xf, yf_noisy, 'Espectro de la Señal con Ruido', 'b')

ax4 = plt.subplot(4, 2, 4)
plot_fft(ax4, xf, yf_lp, 'Espectro - Pasa Bajos', 'g')

ax6 = plt.subplot(4, 2, 6)
plot_fft(ax6, xf, yf_hp, 'Espectro - Pasa Altos', 'r')

ax8 = plt.subplot(4, 2, 8)
plot_fft(ax8, xf, yf_bp, 'Espectro - Pasa Bandas', 'm')

plt.tight_layout()
plt.savefig('grafica_filtros.png', dpi=300)
print("Gráfica guardada exitosamente como 'grafica_filtros.png'")
# plt.show()  # Descomentar si se ejecuta interactivamente para abrir ventana de diálogo

