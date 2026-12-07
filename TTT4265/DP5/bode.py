import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Les inn data (hopper over metadatainformasjon merket med '#')
df = pd.read_csv('bufferboderiktig.csv', comment='#')

# 2. Hent ut frekvens og forsterkning
freq = df['Frequency (Hz)'].values
mag = df['Channel 2 Magnitude (dB)'].values

# Finn toppunkt
max_idx = np.argmax(mag)
f_max = freq[max_idx]
mag_max = mag[max_idx]

# Beregn -3 dB-punkt (3 dB under maksimalverdien, f_L)
target_mag = mag_max - 3.0
idx_low = np.where(mag[:max_idx] <= target_mag)[0][-1]

# Log-lineær interpolasjon for nøyaktig frekvens
x1, x2 = np.log10(freq[idx_low]), np.log10(freq[idx_low + 1])
y1, y2 = mag[idx_low], mag[idx_low + 1]
f_3db = 10 ** (x1 + (target_mag - y1) * (x2 - x1) / (y2 - y1))

# 3. Opprett figur
plt.figure(figsize=(8, 4.5), dpi=150)

# 4. Amplitudeplott
plt.semilogx(
    freq,
    mag,
    color='blue',
    linewidth=1.5,
    label='Forsterkning [dB]',
)

# Plotte toppunkt
plt.plot(
    f_max,
    mag_max,
    'o',
    color='red',
    markersize=6,
    label=f'Toppunkt: {mag_max:.2f} dB',
)

# Plotte -3 dB-punkt
plt.plot(
    f_3db,
    target_mag,
    'o',
    color='green',
    markersize=6,
    label=f'-3 dB punkt ($f_L$): {f_3db:.1f} Hz',
)

# 5. Aksetitler, rutenett og tegnforklaring
plt.xlabel('Frekvens [Hz]')
plt.ylabel('Amplitude [dB]')
plt.title('Bodeplott for buffer: Frekvensrespons')
plt.grid(True, which='both', linestyle=':', alpha=0.7)
plt.legend(loc='lower right', fontsize=10)

# 6. Juster oppsett og lagre/vis
plt.tight_layout()
plt.savefig('bufferbode_plot.png')  # Lagres som bilde for rapporten
plt.show()
