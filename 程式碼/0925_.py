import numpy as np

# 1. 自訂函數一：計算時間常數 Tau
def calc_tau(R, C):
    """計算 RC 電路的時間常數 tau = R * C"""
    return R * C

# 2. 自訂函數二：計算 RC 充電電壓陣列
def rc_charge_voltage(t, R, C, V0=5.0):
    """
    計算給定時間陣列 t 下的電容充電電壓 Vc
    預設電源電壓 V0 為 5.0V
    """
    tau = calc_tau(R, C)  # 函數內部也可以呼叫另一個函數
    Vc = V0 * (1 - np.exp(-t / tau))
    return Vc

# --- 主程式：測試與重複呼叫函數 ---

# 假設時間從 0 到 0.01 秒，產生 100 個點
t_arr = np.linspace(0, 0.01, 100)

# 【測試組 1】電阻 1000 歐姆，電容 1 微法拉 (1e-6 F)
R1, C1 = 1000.0, 1e-6
tau1 = calc_tau(R1, C1)
Vc1 = rc_charge_voltage(t_arr, R1, C1)

print("=== 測試組 1 (R=1k Ohms, C=1uF) ===")
print(f"時間常數 Tau: {tau1:.4f} 秒")
print(f"最終電壓 (t=0.01s): {Vc1[-1]:.2f} V")

# 【測試組 2】更改電阻為 2000 歐姆，再次呼叫相同函數！
R2, C2 = 2000.0, 1e-6
tau2 = calc_tau(R2, C2)
Vc2 = rc_charge_voltage(t_arr, R2, C2)

print("\n=== 測試組 2 (R=2k Ohms, C=1uF) ===")
print(f"時間常數 Tau: {tau2:.4f} 秒")
print(f"最終電壓 (t=0.01s): {Vc2[-1]:.2f} V")