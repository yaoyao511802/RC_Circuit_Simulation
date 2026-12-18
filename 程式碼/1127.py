import numpy as np
import matplotlib.pyplot as plt

# 設定中文字型（避免圖表標題出現亂碼，Windows 適用 Microsoft JhengHei）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei', 'SimHei', 'Arial']
plt.rcParams['axes.unicode_minus'] = False

# 1. 設定 RC 電路參數
R = 1000.0          # 電阻 1 kΩ
C = 1e-6            # 電容 1 μF
tau = R * C         # 時間常數 τ = 0.001 秒 (1 ms)
fc = 1 / (2 * np.pi * tau)  # 截止頻率 fc ≈ 159.15 Hz

# 2. 設定時間軸與取樣率
fs = 50000          # 取樣頻率 50 kHz (確保高頻波形足夠平滑)
dt = 1 / fs
t = np.arange(0, 0.05, dt)  # 模擬總時間 0.05 秒 (50 ms)

# 3. 定義一階 RC 低通濾波器數值模擬函式 (離散時間遞迴法)
def rc_lowpass_filter(v_in, dt, tau):
    v_out = np.zeros_like(v_in)
    alpha = dt / (tau + dt)  # 平滑係數
    for i in range(1, len(v_in)):
        v_out[i] = v_out[i - 1] + alpha * (v_in[i] - v_out[i - 1])
    return v_out

# 4. 產生兩種不同頻率的弦波訊號
f_low = 30.0        # 低頻訊號：30 Hz (遠小於截止頻率 159.15 Hz)
f_high = 800.0      # 高頻訊號：800 Hz (遠大於截止頻率 159.15 Hz)

vin_low = np.sin(2 * np.pi * f_low * t)
vout_low = rc_lowpass_filter(vin_low, dt, tau)

vin_high = np.sin(2 * np.pi * f_high * t)
vout_high = rc_lowpass_filter(vin_high, dt, tau)

# 5. 繪製輸入與輸出波形對比圖
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), dpi=120)

# 上圖：低頻訊號響應
ax1.plot(t * 1000, vin_low, label=f'輸入訊號 Vin ({f_low:.0f} Hz)', color='#4A90E2', linestyle='--', alpha=0.8)
ax1.plot(t * 1000, vout_low, label='輸出訊號 Vout (幾乎無衰減)', color='#D0021B', linewidth=2)
ax1.set_title(f'一階 RC 低通濾波器響應對比 (R={R/1000:.0f}kΩ, C={C*1e6:.0f}μF, 截止頻率 fc={fc:.1f}Hz)\n【低頻測試】f = {f_low:.0f} Hz < fc', fontsize=12, fontweight='bold')
ax1.set_ylabel('電壓 (V)')
ax1.set_ylim(-1.3, 1.3)
ax1.grid(True, linestyle=':', alpha=0.6)
ax1.legend(loc='upper right')

# 下圖：高頻訊號響應 (僅放大前 15 ms 讓高頻波形更清晰)
ax2.plot(t * 1000, vin_high, label=f'輸入訊號 Vin ({f_high:.0f} Hz)', color="#19ADE3", linestyle='--', alpha=0.7)
ax2.plot(t * 1000, vout_high, label='輸出訊號 Vout (明顯衰減)', color='#D0021B', linewidth=2)
ax2.set_title(f'【高頻測試】f = {f_high:.0f} Hz > fc (放大前 15 ms 觀察)', fontsize=12, fontweight='bold')
ax2.set_xlabel('時間 (ms)')
ax2.set_ylabel('電壓 (V)')
ax2.set_xlim(0, 15)
ax2.set_ylim(-1.3, 1.3)
ax2.grid(True, linestyle=':', alpha=0.6)
ax2.legend(loc='upper right')

plt.tight_layout()
plt.savefig('week13_rc_lowpass_filter.png')  # 自動儲存圖檔方便插入報告
plt.show()