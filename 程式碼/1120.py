import matplotlib.pyplot as plt
import numpy as np

# 設定中文字型（避免圖表亂碼，依環境可改為 Microsoft JhengHei 或 SimHei）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']
plt.rcParams['axes.unicode_minus'] = False


def rc_charging(t, V, R, C):
  """計算 RC 電路充電電壓 Vc(t)"""
  tau = R * C
  return V * (1 - np.exp(-t / tau))


# 1. 設定時間序列 (0 到 5 秒，切分 500 個點)
t = np.linspace(0, 5, 500)
V_source = 5.0  # 電源電壓 5V

# 2. 定義多組不同的 (R, C) 參數組合：(電阻歐姆, 電容法拉, 標籤說明)
params = [
    (1000, 0.0005, 'R=1kΩ, C=500μF (τ=0.5s)'),
    (1000, 0.0010, 'R=1kΩ, C=1000μF (τ=1.0s)'),
    (2000, 0.0010, 'R=2kΩ, C=1000μF (τ=2.0s)'),
]

# 3. 繪製多條對比曲線
plt.figure(figsize=(8, 5))

for R, C, label in params:  
  Vc = rc_charging(t, V_source, R, C)
  plt.plot(t, Vc, linewidth=2, label=label)

# 4. 圖表美化與標註
plt.title('不同 R 與 C 參數對電容充電速度之影響', fontsize=14)
plt.xlabel('時間 t (秒)', fontsize=12)
plt.ylabel('電容電壓 Vc (伏特)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(loc='lower right')  # 顯示圖例
plt.tight_layout()
plt.show()