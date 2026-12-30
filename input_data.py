import numpy as np

def ask_int(prompt):
    while True:
        s = input(prompt).strip()
        if s.isdecimal() and int(s) > 0:
            return int(s)
        print("請輸入正整數")

def ask_numbers(prompt):
    while True:
        text = input(prompt).replace(",", " ").replace("，", " ")
        try:
            values = np.array([float(x) for x in text.split()])
        except ValueError:
            print("只能輸入數字")
            continue
        if values.size > 0 and np.all(np.isfinite(values)):
            return values
        print("輸入無效，請重新輸入")

def find_error(c0, t, A, min_points):
    """有問題就回傳原因，沒問題回傳 None"""
    if len(t) != len(A):
        return "時間和濃度的個數不同"
    if len(t) < min_points:
        return f"至少需要 {min_points} 個數據點"
    if t[0] != 0 or np.any(np.diff(t) <= 0):
        return "時間必須從 0 開始並且遞增"
    if np.any(c0 <= 0) or np.any(A <= 0):
        return "濃度必須大於 0"
    if not np.isclose(A[0], c0[0], rtol=0.02):
        return "t=0 的 [A] 和初始濃度 [A]0 不一致"
    if A[-1] >= A[0]:
        return "反應物 A 的濃度應該要下降"
    return None

def ask_experiment(p, min_points):
    while True:
        c0 = []
        for i in range(p):
            name = chr(ord("A") + i)
            values = ask_numbers(f"[{name}]0 (mol/L)：")
            c0.append(values[0])
        c0 = np.array(c0)
        t = ask_numbers("時間 (s)，用空格分開：")
        A = ask_numbers("[A] (mol/L)，用空格分開：")
        error = find_error(c0, t, A, min_points)
        if error is None:
            return {"c0": c0, "t": t, "A": A}
        print(f"錯誤：{error}，請重新輸入這一組\n")

def load_data():
    p = ask_int("有幾個反應物？")
    if p == 1:
        return p, [ask_experiment(p, min_points=6)]

    while True:
        n_exp = ask_int(f"有幾組實驗？(至少 {p + 1} 組) ")
        if n_exp >= p + 1:
            break
    experiments = []
    for j in range(n_exp):
        print(f"\n--- 第 {j + 1} 組 ---")
        experiments.append(ask_experiment(p, min_points=3))

    # 檢查濃度的變化是否足以分離各級數
    X = np.array([[1, *np.log(e["c0"])] for e in experiments])
    if np.linalg.matrix_rank(X) < p + 1:
        raise ValueError("實驗設計無法分離級數，請一次只改變一種反應物的濃度")
    return p, experiments