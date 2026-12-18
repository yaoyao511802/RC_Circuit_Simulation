# 模擬某一時刻的電容電壓 Vc
Vc = int(input("請輸入目前電容電壓 (V): ")) # 嘗試修改這個數值（例如：0.5, 3.2, 4.9）來測試不同條件

# 設定判斷基準 (以 5V 輸入為例)
# 電容充電到 1*Tau 約為 63.2% (3.16V)，到 5*Tau 約視為完全充滿 (99.3%, >4.9V)
if Vc >= 4.9:
    status = "電容已接近完全充滿 (Ready)"
elif Vc >= 3.16:
    status = "電容充電中，已超過一個時間常數 (τ)"
elif Vc > 0:
    status = "電容剛開始充電 (Charging)"
else:
    status = "電容尚未充電或已完全放電 (Discharged)"

print(f"目前電容電壓: {Vc} V")
print(f"電路狀態判斷: {status}")