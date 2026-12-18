import matplotlib.pyplot as plt
import numpy as np


def simulate_rc_discharge(v0=5.0, r=1000.0, c=0.001):
  """模擬 RC 電路放電過程並繪製圖表

  參數:
  v0 -- 初始電壓 (V)
  r -- 電阻 (歐姆)
  c -- 電容 (法拉)
  """
  try:
    # 計算時間常數 tau = R * C
    tau = r * c
    if tau <= 0:
      raise ValueError('時間常數必須大於 0')

    print(f'計算完成：時間常數 tau = {tau} 秒')

    # 產生時間序列 (0 到 5 個時間常數)
    t = np.linspace(0, 5 * tau, 500)

    # 計算放電過程電壓：Vc(t) = V0 * e^(-t / RC)
    vc = v0 * np.exp(-t / tau)

    # 繪製放電曲線
    plt.figure(figsize=(8, 5))
    plt.plot(t, vc, label=f'放電曲線 (RC={tau}s)', color='crimson', linewidth=2)

    # 圖表標籤與裝飾
    plt.title('RC 電路放電過程模擬 (中期優化版)', fontsize=14)
    plt.xlabel('時間 t (秒)', fontsize=12)
    plt.ylabel('電容電壓 Vc (伏特)', fontsize=12)
    plt.axhline(0, color='gray', linestyle='--', linewidth=1)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend(fontsize=12)

    # 顯示圖表
    plt.show()

  except Exception as e:
    print(f'發生錯誤：{e}')


# 執行優化後的函數
if __name__ == '__main__':
  simulate_rc_discharge() 