
# 計算時間常數
tau = R * C

print("RC 時間常數 =", tau, "秒")
import numpy as np
import matplotlib.pyplot as plt

# RC 電路參數
R = 1000       # 電阻，Ω
C = 0.001      # 電容，F
V = 5          # 電源電壓，V

# 時間常數
tau = R * C

print("RC 時間常數 =", tau, "秒")

# 建立時間資料：0 到 5 秒，共 100 個點
t = np.linspace(0, 5, 100)

# 計算電容充電電壓
Vc = V * (1 - np.exp(-t / tau))

# 畫圖
plt.plot(t, Vc)

plt.title("RC Circuit Charging")
plt.xlabel("Time (s)")
plt.ylabel("Capacitor Voltage (V)")
plt.grid()

plt.show() 