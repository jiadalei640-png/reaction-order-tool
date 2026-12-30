from plots import plot_multi
import numpy as np
from input_data import ask_int, ask_numbers
from order import r_squared

def ask_positive(prompt):
    while True:
        x = ask_numbers(prompt)
        if np.all(x > 0):
            return x
        print("數值必須大於 0")

def run_clock():
    p = ask_int("有幾個反應物？")
    while True:
        n = ask_int(f"有幾組實驗？(至少 {p + 1} 組) ")
        if n >= p + 1:
            break

    X, v = [], []
    for j in range(n):
        print(f"\n--- 第 {j + 1} 組（濃度請填混合後的值）---")
        c = [ask_positive(f"[{chr(65 + i)}]0 (mol/L)：")[0] for i in range(p)]
        delta = ask_positive("終點時的 Δc (mol/L)：")[0]
        t = ask_positive("反應時間 (s)，重複多次用空格分開：").mean()
        X.append([1, *np.log(c)])
        v.append(delta / t)

    X, y = np.array(X), np.log(v)
    if np.linalg.matrix_rank(X) < p + 1:
        print("濃度變化不足以分離級數，請一次只改變一種濃度")
        return
    coef = np.linalg.lstsq(X, y, rcond=None)[0]
    for i, m in enumerate(coef[1:]):
        print(f"{chr(65 + i)} 的級數 = {m:.3f}，偏差 = {m - round(m):+.3f}")
    print(f"k = {np.exp(coef[0]):.4g}，R² = {r_squared(y, X @ coef):.5f}")
    plot_multi(np.exp(X[:, 1:]), np.array(v), coef[0], coef[1:])