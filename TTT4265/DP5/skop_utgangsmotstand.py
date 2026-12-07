import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Les inn dataene (hopper over metadata)
df_med = pd.read_csv('utgangsmotstandmedLastRIKTIG.csv', comment='#')
df_uten = pd.read_csv('utgangsmotstandutenLastRIKTIG.csv', comment='#')

t_med = df_med['Time (s)'].values
v_med = df_med['Channel 1 (V)'].values

t_uten = df_uten['Time (s)'].values
v_uten = df_uten['Channel 1 (V)'].values

# 2. Beregn amplitude for begge signalene ((V_maks - V_min) / 2)
amp_med = (np.max(v_med) - np.min(v_med)) / 2.0
amp_uten = (np.max(v_uten) - np.min(v_uten)) / 2.0

# 3. Klipp ut et felles tidsvindu på 2 perioder (2 ms) og synkroniser fasen
t_win = 2e-3  # 2 ms

# Med last: finn stigende nullgjennomgang
crossings_m = np.where((v_med[:-1] < 0) & (v_med[1:] >= 0))[0]
t0_m = t_med[crossings_m[len(crossings_m) // 2]]
mask_m = (t_med >= t0_m) & (t_med <= t0_m + t_win)
t_m_ms = (t_med[mask_m] - t0_m) * 1e3
v_m_plot = v_med[mask_m]

# Uten last: finn stigende middelverdigjennomgang
v_uten_ac = v_uten - np.mean(v_uten)
crossings_u = np.where((v_uten_ac[:-1] < 0) & (v_uten_ac[1:] >= 0))[0]
t0_u = t_uten[crossings_u[len(crossings_u) // 2]]
mask_u = (t_uten >= t0_u) & (t_uten <= t0_u + t_win)
t_u_ms = (t_uten[mask_u] - t0_u) * 1e3
v_u_plot = v_uten[mask_u]

# 4. Plott signalene
plt.figure(figsize=(8, 4.5), dpi=150)
plt.plot(
    t_m_ms,
    v_m_plot,
    label=f'Med last - Amplitude: {amp_med*1000:.1f} mV',
    color='#ff7f0e',
    linewidth=1.5,
)
plt.plot(
    t_u_ms,
    v_u_plot,
    label=f'Uten last - Amplitude: {amp_uten*1000:.1f} mV',
    color='#1f77b4',
    linewidth=1.5,
)

# 5. Aksetitler, rutenett og tegnforklaring med fontsize=10
plt.xlabel('Tid [ms]')
plt.ylabel('Spenning [V]')
plt.title('Måling av utgangsspenning med og uten last')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(fontsize=10, loc='upper right')

plt.tight_layout()
plt.show()
