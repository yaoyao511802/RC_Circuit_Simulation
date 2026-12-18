import numpy as np
import matplotlib.pyplot as plt

# 設定中文字型（Windows 適用 Microsoft JhengHei）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei', 'SimHei', 'Arial']
plt.rcParams['axes.unicode_minus'] = False

# 1. 設定 RC 電路參數（與時域模擬一致）
R = 1000.0          # 電阻 1 kΩ
C = 1e-6            # 電容 1 μF
tau = R * C         # 時間常數 τ = 0.001 s
fc = 1 / (2 * np.pi * tau)  # 截止頻率 fc ≈ 159.15 Hz

# 2. 建立對數頻率軸 (從 1 Hz 到 100,000 Hz，共 1000 個對數等距點)
f = np.logspace(0, 5, 1000)
omega = 2 * np.pi * f

# 3. 計算複數轉移函數 H(jω) = 1 / (1 + jωRC)
H = 1 / (1 + 1j * omega * tau)

# 計算振幅增益 (dB) 與 相位角 (度)
magnitude_db = 20 * np.log10(np.abs(H))
phase_deg = np.angle(H, deg=True)

# 計算截止頻率 fc 處的精確數值
mag_fc = -3.0103    # 20 * log10(1 / sqrt(2))
phase_fc = -45.0    # -arctan(1)

# 4. 繪製波德圖（上下雙子圖，共用 X 軸）
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7.5), dpi=120, sharex=True)

# --- 上圖：振幅增益曲線 (Magnitude Plot) ---
ax1.semilogx(f, magnitude_db, color='#D0021B', linewidth=2.2, label='增益響應 $|H(f)|$ (dB)')

# 繪製漸近線輔助線（通帶 0 dB 與 阻帶 -20 dB/decade 斜線）
ax1.axhline(0, color='gray', linestyle='--', linewidth=1, alpha=0.6)
f_asymp = f[f >= fc]
ax1.semilogx(f_asymp, -20 * np.log10(f_asymp / fc), color='#4A90E2', linestyle=':', linewidth=1.5, label='理論漸近線 (-20 dB/decade)')

# 標記 -3dB 截止頻率點
ax1.axvline(fc, color='#2E7D32', linestyle='--', linewidth=1.2, alpha=0.8)
ax1.plot(fc, mag_fc, 'o', color='#2E7D32', markersize=7)
ax1.annotate(f'截止頻率 fc = {fc:.1f} Hz\n增益 = {mag_fc:.2f} dB (振幅 70.7%)',
             xy=(fc, mag_fc), xytext=(fc * 2.2, mag_fc + 6),
             arrowprops=dict(arrowstyle='->', color='#2E7D32', lw=1.2),
             fontsize=10, fontweight='bold', color='#1B5E20',
             bbox=dict(boxstyle='round,pad=0.3', fc='#E8F5E9', ec='#2E7D32', lw=1))

ax1.set_title(f'一階 RC 低通濾波器波德圖 (R={R/1000:.0f}kΩ, C={C*1e6:.0f}μF, fc={fc:.1f}Hz)', fontsize=13, fontweight='bold')
ax1.set_ylabel('增益 Magnitude (dB)', fontsize=11)
ax1.set_ylim(-60, 10)
ax1.grid(True, which='both', linestyle=':', alpha=0.6)
ax1.legend(loc='lower left')

# --- 下圖：相位延遲曲線 (Phase Plot) ---
ax2.semilogx(f, phase_deg, color='#4A90E2', linewidth=2.2, label='相位延遲 $\\phi(f)$ (度)')

# 標記 fc 處的 -45° 相位點
ax2.axvline(fc, color='#2E7D32', linestyle='--', linewidth=1.2, alpha=0.8)
ax2.plot(fc, phase_fc, 'o', color='#2E7D32', markersize=7)
ax2.annotate(f'fc 處相位 = {phase_fc:.0f}°',
             xy=(fc, phase_fc), xytext=(fc * 2.2, phase_fc + 12),
             arrowprops=dict(arrowstyle='->', color='#2E7D32', lw=1.2),
             fontsize=10, fontweight='bold', color='#1B5E20',
             bbox=dict(boxstyle='round,pad=0.3', fc='#E8F5E9', ec='#2E7D32', lw=1))

ax2.set_xlabel('頻率 Frequency (Hz) [對數刻度]', fontsize=11)
ax2.set_ylabel('相位 Phase (度)', fontsize=11)
ax2.set_ylim(-100, 10)
ax2.set_yticks([0, -30, -45, -60, -90])
ax2.grid(True, which='both', linestyle=':', alpha=0.6)
ax2.legend(loc='lower left')

plt.tight_layout()
plt.savefig('week13_rc_bode_plot.png')  # 自動儲存圖檔
plt.show()