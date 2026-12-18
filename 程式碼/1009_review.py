import numpy as np
import math


def calculate_rc_charging(R, C, V0):
    """計算 RC 充電電路的時間常數與各 τ 時間點的電壓表現

    R: 電阻 (歐姆 Ohm)
    C: 電容 (法拉 Farad)
    V0: 電源總電壓 (伏特 V)
    """
    # 1. 時間常數 tau = R * C (秒)
    tau = R * C

    print(f"=== RC 電路基本參數 ===")
    print(f"電阻 R = {R} Ω")
    print(f"電容 C = {C} F")
    print(f"電源電壓 V0 = {V0} V")
    print(f"時間常數 τ = R * C = {tau:.4f} 秒\n")

    print("=== 充電過程分析 (V_c(t) = V0 * (1 - e^(-t/τ))) ===")

    # 2. 測試經過 1~5 個時間常數 (tau) 時的電壓變化
    for n in range(1, 6):
        t = n * tau
        # 充電公式：Vc = V0 * (1 - exp(-t/tau))
        # 由於 t = n * tau，相當於 Vc = V0 * (1 - exp(-n))
        percentage = (1 - math.exp(-n)) * 100
        Vc = V0 * (1 - math.exp(-n))

        print(
            f"t = {n}τ ({t:.4f}秒) : 電壓 Vc = {Vc:.2f} V ({percentage:.1f}%)"
        )


# 設定電路參數：R =, C , V0 
calculate_rc_charging(R=float(input("請輸入電阻R的值:")), C=float(input("請輸入電容C的值:")), V0=float(input("請輸入電壓V0值:")))