# 1. 宣告電路參數變數
R = 1000.0       # 電阻 Resistance (歐姆 Ohms), float
C = 0.000001     # 電容 Capacitance (法拉 Farads), float
V_in = 5.0       # 輸入電壓 (伏特 Volts), float

# 2. 計算 RC 時間常數 (Tau = R * C)
tau = R * C

# 3. 格式化輸出結果
print(f"--- 電路參數設定 ---")
print(f"電阻 R: {R} Ohms")
print(f"電容 C: {C} Farads")
print(f"時間常數 Tau (τ): {tau} 秒")
print(f"變數 tau 的資料型態為: {type(tau)}")