import csv
import os
import matplotlib.pyplot as plt
import numpy as np

# 1. 建立專案輸出資料夾（為第 16 週整理專案目錄做準備）
os.makedirs("data", exist_ok=True)
os.makedirs("output", exist_ok=True)

# 2. 設定 RC 電路參數與時間軸
R = 10_000        # 電阻 10 kΩ
C = 100e-6        # 電容 100 μF
V_in = 5.0        # 輸入電源 5 V
tau = R * C       # 時間常數 τ = 1.0 秒

t = np.linspace(0, 5 * tau, 500)  # 模擬 0 到 5τ，共 500 個取樣點
v_c_charge = V_in * (1 - np.exp(-t / tau))      # 充電電壓曲線
v_c_discharge = V_in * np.exp(-t / tau)         # 放電電壓曲線
i_charge = (V_in / R) * np.exp(-t / tau) * 1000 # 充電電流 (換算為 mA)

# 3. 將模擬數據導出為 CSV 檔（使用 utf-8-sig 確保 Excel 開啟中文不亂碼）
csv_path = os.path.join("data", "rc_simulation_data.csv")
with open(csv_path, mode="w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["時間_s", "充電電壓_V", "放電電壓_V", "充電電流_mA"])
    for row in zip(t, v_c_charge, v_c_discharge, i_charge):
        writer.writerow([f"{val:.6f}" for val in row])

print(f"CSV 數據已成功導出至：{csv_path}")

# 4. 設定 Matplotlib 中文字型與視覺化美化
plt.rcParams["font.sans-serif"] = ["Microsoft JhengHei", "Noto Sans CJK TC", "Arial"]
plt.rcParams["axes.unicode_minus"] = False  # 正常顯示負號

fig, ax = plt.subplots(figsize=(9, 5.2), dpi=300)

# 使用對比明確、適合簡報與學習歷程的配色（深藍 vs 珊瑚橘）
color_charge = "#1D4ED8"
color_discharge = "#EA580C"

ax.plot(t, v_c_charge, label="電容充電電壓 $V_C(t)$", color=color_charge, linewidth=2.4)
ax.plot(t, v_c_discharge, label="電容放電電壓 $V_C(t)$", color=color_discharge, linewidth=2.4, linestyle="--")

# 標示 1τ (63.2% V_in) 關鍵特徵點
v_tau = V_in * (1 - np.exp(-1))
ax.scatter([tau], [v_tau], color="#0F172A", zorder=5, s=45)
ax.annotate(
    f"1τ = {tau:.1f}s ({v_tau:.2f}V, 63.2%)",
    xy=(tau, v_tau),
    xytext=(tau + 0.45, v_tau - 0.65),
    arrowprops=dict(arrowstyle="->", color="#475569", lw=1.2),
    fontsize=10,
    fontweight="bold",
    color="#1E293B"
)

# 5. 圖表標題、座標軸與版面細節調整
ax.set_title("RC 串聯電路充放電暫態響應模擬 ($R=10\\mathrm{k}\\Omega, C=100\\mu\\mathrm{F}$)", fontsize=13, fontweight="bold", pad=14)
ax.set_xlabel("時間 Time (s)", fontsize=11, labelpad=8)
ax.set_ylabel("電容端電壓 Voltage (V)", fontsize=11, labelpad=8)
ax.set_xlim(0, 5 * tau)
ax.set_ylim(0, V_in * 1.1)

# 去掉上方與右方多餘邊框，並加上淡灰色虛線網格
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(True, linestyle=":", alpha=0.6, color="#94A3B8")
ax.legend(frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1", fontsize=10, loc="center right")

plt.tight_layout()

# 6. 高解析度輸出（300 DPI 適合放進學習歷程 PDF）
img_path = os.path.join("output", "rc_transient_response_300dpi.png")
plt.savefig(img_path,dpi=300, bbox_inches="tight")
print(f"高解析度圖表已儲存至：{img_path}")

plt.show()