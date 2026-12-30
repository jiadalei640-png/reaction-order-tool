import numpy as np

# 適用任意級數 n（含小數）。n = 1 要另外處理，因為公式會除以 0

def rate_constant(t, A, order):
    if np.isclose(order, 1):
        return -np.polyfit(t, np.log(A), 1)[0]
    # [A]^(1-n) = [A]0^(1-n) + (n-1)kt
    slope = np.polyfit(t, A ** (1 - order), 1)[0]
    return slope / (order - 1)

def half_life(k, A0, order):
    if np.isclose(order, 1):
        return np.log(2) / k
    return (2 ** (order - 1) - 1) / ((order - 1) * k * A0 ** (order - 1))

def simulate(t, k, A0, order):
    if np.isclose(order, 1):
        return A0 * np.exp(-k * t)
    base = A0 ** (1 - order) + (order - 1) * k * t
    if order < 1:
        base = np.maximum(base, 0)        # 反應物用完後濃度維持 0
    return base ** (1 / (1 - order))
