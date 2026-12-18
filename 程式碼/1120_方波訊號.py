import matplotlib.pyplot as plt
import numpy as np
from scipy import signal  # 用來產生標準方波訊號

# 設定中文字型
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']
plt.rcParams['axes.unicode_minus'] = False

# 1. 設定電路參數
R = 1000  # 電阻 1kΩ
C = 0.0005  # 電容 500μF (時間常數 τ = 0.5秒)
tau = R * C
V_high = 5.0  # 方波高電位 5V

# 2. 建立時間軸 (0 到 6 秒，切分 1000 個點)
t = np.linspace(0, 6, 1000)
dt = t[1] - t[0]  # 每個時間步長的間隔

# 3. 產生方波輸入訊號 (頻率 0.5 Hz，代表每 2 秒完成一次高/低電位循環)
# signal.square 輸出為 +1 與 -1，透過公式轉換為 5V 與 0V
V_in = V_high * 0.5 * (signal.square(2 * np.pi * 0.5 * t) + 1)

# 4. 模擬電容電壓隨時間的連續變化
Vc = np.zeros_like(t)  # 建立全為 0 的陣列存放電容電壓
for i in range(1, len(t)):
  # 根據微分方程離散化：dVc/dt = (V_in - Vc) / tau
  Vc[i] = Vc[i - 1] + (V_in[i - 1] - Vc[i - 1]) * (dt / tau)

# 5. 繪製輸入方波與電容響應對比圖
plt.figure(figsize=(9, 5))
plt.plot(
    t, V_in, linestyle='--', color='gray', linewidth=1.5, label='輸入方波訊號 (Vin)'
)
plt.plot(t, Vc, color='#1f77b4', linewidth=2.5, label='電容端電壓 (Vc)')

plt.title('方波訊號輸入下的 RC 電路充放電循環模擬', fontsize=14)
plt.xlabel('時間 t (秒)', fontsize=12)
plt.ylabel('電壓 (伏特)', fontsize=12)
plt.ylim(-0.5, 5.8)  # 留一點上下空間讓圖表更好看
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(loc='upper right')
plt.tight_layout()
plt.show()