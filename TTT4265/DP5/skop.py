import matplotlib.pyplot as plt
import pandas as pd

# 1. Les inn data (hopper over metadatainformasjon merket med '#')
df = pd.read_csv('bufferskop.csv', comment='#')

# 2. Gjør om tid fra sekunder til millisekunder for penere akser
time_ms = df['Time (s)'] * 1000

# Beregn peak-to-peak
vpp1 = df['Channel 1 (V)'].max() - df['Channel 1 (V)'].min()
vpp2 = df['Channel 2 (V)'].max() - df['Channel 2 (V)'].min()

# 3. Opprett figur
plt.figure(figsize=(8, 4.5), dpi=150)

plt.plot(
    time_ms,
    df['Channel 1 (V)'],
    label=f'$v_{{inn}}$ (Kanal 1) — $V_{{pp}} = {vpp1:.2f}$ V',
    color='#1f77b4',
    linewidth=1.5,
)
plt.plot(
    time_ms,
    df['Channel 2 (V)'],
    label=f'$v_{{ut}}$ (Kanal 2) — $V_{{pp}} = {vpp2:.2f}$ V',
    color='#ff7f0e',
    linewidth=1.5,
    linestyle='--',
)

# 4. Tidsutsnitt for å vise noen få perioder (signalet er på 1 kHz = 1 ms per periode)
plt.xlim(-0.5, 2.5)  # Viser 3 perioder rundt triggerpunktet (t = 0)

# 5. Aksetitler, rutenett og tegnforklaring
plt.xlabel('Tid [ms]')
plt.ylabel('Spenning [V]')
plt.title('Oscilloskopmåling: Inngangs- og utgangssignal for buffer')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(loc='upper right', fontsize=12)

# 6. Juster oppsett og lagre/vis
plt.tight_layout()
plt.savefig('bufferskop_plot.png')  # Lagres som bilde for rapporten
plt.show()
