import numpy as np

# --- 題目一 ---
# 1. 建立時間陣列 (0 到 0.5 秒, 200 個點)
t = np.linspace(0, 0.5, 200)

print("--- 題目一 ---")
print("數據點總數:", len(t))
print("前 5 個時間點:", t[:5])

# --- 題目二 ---
V0 = 10.0
tau = 0.05

# 2. 計算放電電壓 (請注意是放電公式，沒有 1 -)
Vc = V0 * np.exp(-t / tau)

print("\n--- 題目二 ---")
print("初始電壓 (t=0):", Vc[0])
print("最終電壓 (t=0.5):", Vc[-1])

# --- 題目三 ---
# 3. 計算統計量
mean_val = np.mean(Vc)
max_val = np.max(Vc)
min_val = np.min(Vc)

print("\n--- 題目三 ---")
print("平均電壓:", mean_val)
print("最大電壓:", max_val)
print("最小電壓:", min_val)