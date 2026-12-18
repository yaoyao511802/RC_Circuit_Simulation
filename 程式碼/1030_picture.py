import matplotlib.pyplot as plt
import numpy as np

# 設定中文字體支援（避免中文亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # Windows 可用微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正常顯示負號

# 1. 設定電路參數
V_source = 10.0  # 電源電壓 (V)
R = 1000.0  # 電阻 (奧姆, Ω)
C = 0.001  # 電容 (法拉, F)
tau = R * C  # 時間常數 Tau (秒, s)

print(f'計算出的時間常數 Tau (RC) = {tau} 秒')

# 2. 產生時間序列資料 (0 到 5 秒，共 500 個點)
t = np.linspace(0, 5 * tau, 500)

# 3. 計算對應的充電電壓
Vc = V_source * (1 - np.exp(-t / tau))

# 4. 繪製充電曲線圖
plt.figure(figsize=(10, 6), dpi=150)
plt.plot(t, Vc, label=f'充電電壓 $V_c(t)$ ($\\tau$ = {tau}s)', color='b', linewidth=2.5)

# 標註關鍵時間點 (t = 1*tau 時，電壓約為 63.2%)
v_tau = V_source * (1 - np.exp(-1))
plt.scatter([tau], [v_tau], color='red', zorder=5)
plt.annotate(
    f'1 $\\tau$ ({tau}s, {v_tau:.2f}V)\n電壓達 63.2%',
    xy=(tau, v_tau),
    xytext=(tau + 0.2 * tau, v_tau - 1.5),
    arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
    fontsize=10,
)

# 圖表裝飾與標籤
plt.title('RC 電路充電電壓隨時間變化曲線', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('時間 $t$ (秒)', fontsize=12)
plt.ylabel('電容電壓 $V_c$ (伏特)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.axhline(y=V_source, color='gray', linestyle=':', label=f'電源電壓 ({V_source}V)')
plt.legend(fontsize=11, loc='lower right')
plt.ylim(0, V_source * 1.1)

# 顯示圖表
plt.show()