import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Les inn måledata (hopper over metadata)
df = pd.read_csv('skopklipping.csv', comment='#')
t = df['Time (s)'].values
v_meas = df['Channel 1 (V)'].values

# 2. Definer referansesignalet fra Wavegen (fra metadata)
# 1 kHz sinus, amplitude 750 mV, 0 V offset
f_gen = 1000.0  # Hz
amp_gen = 0.75  # 750 mV

# 3. Beregn amplitude for målt signal ((V_maks - V_min) / 2)
amp_meas = (np.max(v_meas) - np.min(v_meas)) / 2.0

# 4. Klipp ut et representativt tidsvindu på 3 perioder (3 ms)
crossings = np.where((v_meas[:-1] < 0) & (v_meas[1:] >= 0))[0]
idx_0 = crossings[len(crossings) // 2]
t0 = t[idx_0]

t_win = 3e-3
mask = (t >= t0) & (t <= t0 + t_win)
t_ms = (t[mask] - t0) * 1e3
v_meas_win = v_meas[mask]
v_gen_win = amp_gen * np.sin(2 * np.pi * f_gen * (t[mask] - t0))

# 5. Plott signalene
plt.figure(figsize=(8, 4.5), dpi=150)
plt.plot(
    t_ms,
    v_gen_win,
    '--',
    linewidth=1.5,
    color='#ff7f0e',
    label=f'Innsignal (Wavegen C1) - Amplitude: {amp_gen*1000:.1f} mV',
)
plt.plot(
    t_ms,
    v_meas_win,
    linewidth=1.5,
    color='#1f77b4',
    label=f'Målt signal (klipping) - Amplitude: {amp_meas*1000:.1f} mV',
)

# 6. Aksetitler, rutenett og tegnforklaring med fontsize=10
plt.xlabel('Tid [ms]')
plt.ylabel('Spenning [V]')
plt.title('Måling av klipping (forvrengning) vs. uforvrengt innsignal')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(fontsize=10, loc='upper right')

plt.tight_layout()
plt.show()
