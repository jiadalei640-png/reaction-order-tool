import numpy as np

# 實測數據：K2S2O8 體積, NaI 體積 (mL), 平均變色時間 (s)
DATA = np.array([[2.0, 2.0, 90.0],
                 [4.0, 2.0, 49.0],
                 [2.0, 4.0, 47.0]])
DELTA_C = 0.00025      # M
TOTAL = 10.0           # mL


def concentrations(x, v):
    """混合後濃度：過硫酸根, 碘離子"""
    return 0.10 * x / TOTAL, 0.20 * v / TOTAL


def fit():
    A, B = concentrations(DATA[:, 0], DATA[:, 1])
    X = np.column_stack([np.ones(3), np.log(A), np.log(B)])
    y = np.log(DELTA_C / DATA[:, 2])
    lnk, m, n = np.linalg.lstsq(X, y, rcond=None)[0]
    return np.exp(lnk), m, n


def predict_time(x, v, k, m, n):
    A, B = concentrations(x, v)
    return DELTA_C / (k * A**m * B**n)


def design(target, k, m, n):
    for v in (2.0, 4.0):                      # NaI 體積
        B = 0.20 * v / TOTAL
        A = (DELTA_C / (target * k * B**n)) ** (1 / m)
        x = A * TOTAL / 0.10                  # K2S2O8 體積
        x = round(x / 0.05) * 0.05            # 吸量管分度 0.05 mL
        if 1.0 <= x <= 4.0:
            return x, v
    return None


def ask_positive(prompt, default=None):
    while True:
        s = input(prompt).strip()
        if s == "" and default is not None:
            return default
        try:
            value = float(s)
            if 0 < value < float("inf"):
                return value
        except ValueError:
            pass
        print("請輸入大於 0 的數字")


if __name__ == "__main__":
    k, m, n = fit()
    t1 = ask_positive("今天第 1 組的變色時間 (s)，沒做就按 Enter：", DATA[0, 2])
    k *= DATA[0, 2] / t1                      # 依當天條件校正 k
    target = ask_positive("想要幾秒變色？")
    result = design(target, k, m, n)
    if result is None:
        low = predict_time(4.0, 4.0, k, m, n)
        high = predict_time(1.0, 2.0, k, m, n)
        print(f"超出範圍，請輸入約 {low:.0f} 到 {high:.0f} 秒")
    else:
        x, v = result
        print(f"\n--- {target:g} 秒配方 (總體積 10 mL) ---")
        print(f"0.20 M   NaI      {v:.2f} mL")
        print(f"0.20 M   NaCl     {4 - v:.2f} mL")
        print(f"0.0050 M Na2S2O3  1.00 mL")
        print(f"2%       澱粉     1.00 mL")
        print(f"0.10 M   K2SO4    {4 - x:.2f} mL")
        print(f"0.10 M   K2S2O8   {x:.2f} mL  (最後加入並開始計時)")
        print(f"預測變色時間：{predict_time(x, v, k, m, n):.1f} s")