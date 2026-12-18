import numpy as np
import matplotlib.pyplot as plt

# --- 1. 設定中文顯示與字型 ---
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # Windows 設定微軟正黑體
plt.rcParams['axes.unicode_minus'] = False                # 修正負號 '-' 顯示問題

# --- 2. 準備 RC 電路數據 ---
R = float(input("請輸入電阻值 (Ohms): "))       # 電阻 1000 歐姆
C = float(input("請輸入電容值 (F): "))        # 電容 1 微法拉
tau = R * C      # 時間常數 τ = 0.001 秒
V0 = float(input("請輸入輸入電壓 (V): "))      # 輸入電壓 5V

# 時間陣列 (0 到 5 個時間常數)
t = np.linspace(0, 5 * tau, 100)

# 充電與放電公式
Vc_charge = V0 * (1 - np.exp(-t / tau))
Vc_discharge = V0 * np.exp(-t / tau)

# --- 3. 開始繪圖 ---
plt.figure(figsize=(8, 5))  # 設定圖表畫布大小 (寬, 高)

# 繪製充電與放電曲線 (設定顏色、線條寬度與圖例標籤)
plt.plot(t * 1000, Vc_charge, color='blue', linewidth=2, label='充電過程 Vc(t)')
plt.plot(t * 1000, Vc_discharge, color='red', linestyle='--', linewidth=2, label='放電過程 Vc(t)')

# 設定座標軸標籤與標題
plt.xlabel('時間 (毫秒 ms)', fontsize=12)
plt.ylabel('電容電壓 (伏特 V)', fontsize=12)
plt.title('RC 電路充放電響應曲線圖', fontsize=14)

# 設定網格線與圖例
plt.grid(True, linestyle=':', alpha=0.7)  # alpha 設定透明度
plt.legend(loc='center right', fontsize=10) # 設定圖例位置

# 顯示圖表
plt.show()