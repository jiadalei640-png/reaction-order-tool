import numpy as np

def r_squared(y, y_fit):
    ss_res = np.sum((y - y_fit) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    if np.isclose(ss_tot, 0):
        return float("nan")
    return 1 - ss_res / ss_tot

def integral_order(t, A):
    """R² 法：回傳最直的級數，以及三個 R²"""
    data = {0: A, 1: np.log(A), 2: 1 / A}
    scores = {}
    for order, y in data.items():
        slope, intercept = np.polyfit(t, y, 1)
        scores[order] = r_squared(y, slope * t + intercept)
    best = max(scores, key=scores.get)
    return best, scores

def differential_order(t, A):
    """微分法：回傳實驗級數 n"""
    # 相鄰兩點的平均速率，濃度取幾何平均（0、1、2 級時沒有離散誤差）
    rate = -np.diff(A) / np.diff(t)
    A_mid = np.sqrt(A[:-1] * A[1:])
    ok = rate > 0
    if ok.sum() < 3:
        raise ValueError("可用數據不足，請增加量測點")
    n, ln_k = np.polyfit(np.log(A_mid[ok]), np.log(rate[ok]), 1)
    return n

def multi_order(experiments):
    """初速率法：回傳各反應物級數、R²、各組初速率"""
    v0 = []
    for e in experiments:
        slope, intercept = np.polyfit(e["t"][:3], e["A"][:3], 1)
        if slope >= 0:
            raise ValueError("初期濃度沒有下降，請檢查數據")
        v0.append(-slope)
    v0 = np.array(v0)

    X = np.array([[1, *np.log(e["c0"])] for e in experiments])
    y = np.log(v0)
    coef = np.linalg.lstsq(X, y, rcond=None)[0]
    return coef[1:], r_squared(y, X @ coef), v0
