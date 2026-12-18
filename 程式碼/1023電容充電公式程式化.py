import numpy as np

# 1. 設定電路參數
V = 5.0      # 輸入電源電壓 (V)
R = 1000.0   # 電阻 1000 歐姆
C = 1e-3     # 電容 0.001 法拉 (時間常數 tau = R * C = 1 秒)
tau = R * C

# 2. 建立時間陣列 (0 到 5 秒，產生 100 個數據點)
t = np.linspace(0, 5, 100)

# 3. 向量化計算電壓 Vc(t)
Vc = V * (1 - np.exp(-t / tau))

# 4. 印出關鍵時間點的電壓結果
print("t = 0 秒時的電壓:", Vc[0], "V")
print("t = 1 秒 (1*tau) 時的電壓:", Vc[np.abs(t - 1.0).argmin()], "V")#np.abs(t - 1.0).argmin() 找到最接近 1 秒的索引
print("t = 2 秒 (2*tau) 時的電壓:", V
print("t = 5 秒 (5*tau) 時的電壓:", Vc[-1], "V")