import matplotlib.pyplot as plt
import numpy as np

# 1. 模組化定義 RL 電路與可變電源模擬函數
def simulate_rl_step(R, L, V_in, t_max_factor=5):
    """計算 RL 串聯電路在直流步階電源下的電流變化 I(t)"""
    tau_L = L / R  # 電感時間常數 τ = L / R
    t = np.linspace(0, t_max_factor * tau_L, 500)
    i_t = (V_in / R) * (1 - np.exp(-t / tau_L))
    return t, i_t, tau_L

def simulate_ac_source(R, C, V_amp, freq, duration=0.05):
    """計算可變正弦波交流電源輸入時的 RC 濾波輸出"""
    t = np.linspace(0, duration, 1000)
    omega = 2 * np.pi * freq
    v_in = V_amp * np.sin(omega * t)
    # 穩態交流響應公式（增益與相位延遲）
    gain = 1 / np.sqrt(1 + (omega * R * C) ** 2)
    phase = -np.arctan(omega * R * C)
    v_out = V_amp * gain * np.sin(omega * t + phase)
    return t, v_in, v_out

# 2. 執行兩組進階延伸模擬
# (A) RL 電路：R = 100 Ω, L = 0.5 H, V_in = 10 V
t_rl, i_rl, tau_L = simulate_rl_step(R=100, L=0.5, V_in=10.0)

# (B) 可變交流電源 (60Hz 正弦波)：R = 10 kΩ, C = 1 μF, V_amp = 5 V
t_ac, v_in_ac, v_out_ac = simulate_ac_source(R=10_000, C=1e-6, V_amp=5.0, freq=60)

# 3. 繪製上下對照子圖（視窗尺寸適中，不撐爆螢幕）
plt.rcParams["font.sans-serif"] = ["Microsoft JhengHei", "Noto Sans CJK TC", "Arial"]
plt.rcParams["axes.unicode_minus"] = False

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6.2))

# 子圖一：RL 電感充電電流曲線
ax1.plot(t_rl * 1000, i_rl * 1000, color="#0D9488", linewidth=2.2, label="電感電流 $I_L(t)$")
ax1.axvline(tau_L * 1000, color="#64748B", linestyle="--", linewidth=1.2, label=f"1τ = {tau_L*1000:.1f} ms")
ax1.set_title("延伸實驗一：RL 串聯電路電流暫態響應 ($R=100\\Omega, L=0.5\\mathrm{H}$)", fontsize=11, fontweight="bold")
ax1.set_xlabel("時間 Time (ms)", fontsize=9.5)
ax1.set_ylabel("電流 Current (mA)", fontsize=9.5)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.grid(True, linestyle=":", alpha=0.6)
ax1.legend(loc="lower right", fontsize=9)

# 子圖二：可變正弦波電源輸入 vs 輸出
ax2.plot(t_ac * 1000, v_in_ac, color="#94A3B8", linestyle="--", linewidth=1.8, label="輸入正弦波 $V_{in}(t)$ (60Hz)")
ax2.plot(t_ac * 1000, v_out_ac, color="#2563EB", linewidth=2.2, label="電容輸出電壓 $V_{out}(t)$")
ax2.set_title("延伸實驗二：可變交流電源（60Hz 正弦波）RC 響應對比", fontsize=11, fontweight="bold")
ax2.set_xlabel("時間 Time (ms)", fontsize=9.5)
ax2.set_ylabel("電壓 Voltage (V)", fontsize=9.5)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.grid(True, linestyle=":", alpha=0.6)
ax2.legend(loc="upper right", fontsize=9)

plt.tight_layout()
plt.savefig("output/week15_advanced_rl_ac.png", dpi=300, bbox_inches="tight")
plt.show()