import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Les inn oscilloskopdataene
df = pd.read_csv('inngangsmotstand.csv', comment='#')
t = df['Time (s)'].values
ch1 = df['Channel 1 (V)'].values
ch2 = df['Channel 2 (V)'].values

# 2. Beregn amplitude for begge kanalene ((V_maks - V_min) / 2)
amp1 = (np.max(ch1) - np.min(ch1)) / 2.0
amp2 = (np.max(ch2) - np.min(ch2)) / 2.0

# 3. Klipp ut et representativt tidsvindu (3 perioder: 0 til 3 ms)
mask = (t >= 0) & (t <= 3e-3)
t_ms = t[mask] * 1e3

# 4. Plott signalene
plt.figure(figsize=(8, 4.5), dpi=150)
plt.plot(
    t_ms,
    ch1[mask],
    label=f'Kanal 1 ($v_1$) - Amplitude: {amp1*1000:.1f} mV',
    color='#ff7f0e',
    linewidth=1.5,
)
plt.plot(
    t_ms,
    ch2[mask],
    label=f'Kanal 2 ($v_2$) - Amplitude: {amp2*1000:.1f} mV',
    color='#1f77b4',
    linewidth=1.5,
    linestyle='--',
)

# 5. Formatering og tegnforklaring med fontsize=10
plt.xlabel('Tid [ms]')
plt.ylabel('Spenning [V]')
plt.title('Måling av inngangsmotstand')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(fontsize=10, loc='upper right')

plt.tight_layout()
plt.show()
