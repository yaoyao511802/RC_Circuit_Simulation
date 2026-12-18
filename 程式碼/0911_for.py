import math

R = 1000.0
C = 0.000001
V_in = 5.0
tau = R * C  # 0.001 秒

print("--- 模擬 0 到 5 個時間常數的電壓變化 ---")
print("時間(秒)\t時間倍數\t電容電壓(V)")

# 使用 for 迴圈模擬 t = 0*tau, 1*tau, 2*tau, ..., 5*tau
for i in range(6):
    t = i * tau
    # 充電公式：Vc(t) = Vin * (1 - e^(-t / tau))
    Vc = V_in * (1 - math.exp(-t / tau))
    
    print(f"{t:.4f}s\t{i} * τ\t{Vc:.2f} V")