import matplotlib.pyplot as plt
import numpy as np

# 設定中文字型（若圖表中文出現方框可取消註解並調整字型）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']
plt.rcParams['axes.unicode_minus'] = False

# 1. 設定電路參數
V0 = 5.0  # 初始電壓 (伏特)
R = 1000.0  # 電阻 (歐姆, 1 kΩ)
C = 0.001  # 電容 (法拉, 1 mF)

# 計算時間常數 tau = R * C (秒)
tau = R * C
print(f'時間常數 tau = {tau} 秒')

# 2. 產生時間序列 (從 0 到 5 個時間常數，共 500 個點)
t = np.linspace(0, 5 * tau, 500)

# 3. 計算放電過程電壓：Vc(t) = V0 * e^(-t / RC)
Vc = V0 * np.exp(-t / tau)

# 4. 繪製放電曲線
plt.figure(figsize=(8, 5))
plt.plot(t, Vc, label=f'放電曲線 (RC = {tau}s)', color='crimson', linewidth=2)

# 圖表裝飾與標籤
plt.title('RC 電路放電過程模擬', fontsize=14)
plt.xlabel('時間 t (秒)', fontsize=12)
plt.ylabel('電容電壓 Vc (伏特)', fontsize=12)
plt.axhline(0, color='gray', linestyle='--', linewidth=1)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(fontsize=12)

# 顯示圖表
plt.show()