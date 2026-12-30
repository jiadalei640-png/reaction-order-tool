import numpy as np
from input_data import load_data
from order import integral_order, differential_order, multi_order
from kinetics import rate_constant, half_life
from plots import plot_single, plot_multi
from clock import run_clock

if input("1=濃度-時間數據  2=秒錶/碘鐘實驗：").strip() == "2":
    run_clock()
    raise SystemExit

p, experiments = load_data()

if p == 1:
    t, A = experiments[0]["t"], experiments[0]["A"]
    best, scores = integral_order(t, A)
    n = differential_order(t, A)
    for order, score in scores.items():
        print(f"{order} 級的 R² = {score:.5f}")
    print(f"理論級數 = {best}，實驗級數 = {n:.3f}，偏差 = {n - best:+.3f}")
    used = best                       # 後續計算使用的級數
    if abs(n - best) > 0.2:
        used = n
        print("警告：兩種方法差異較大，可能是非整數級數或數據有誤")
        print(f"以下改用實驗級數 {n:.3f} 計算")
    if A[-1] > 0.5 * A[0]:
        print("警告：轉化率低於 50%，R² 法可能分不出級數")
    k = rate_constant(t, A, used)
    unit = f"(mol/L)^{1 - used:.3g}/s"
    print(f"k = {k:.4g} {unit}，半衰期 = {half_life(k, A[0], used):.4g} s")
    plot_single(t, A, k, used)
else:
    orders, r2, v0 = multi_order(experiments)
    for i, m in enumerate(orders):
        name = chr(ord("A") + i)
        print(f"{name} 的級數 = {m:.3f}，偏差 = {m - round(m):+.3f}")
    print(f"R² = {r2:.5f}")
    C = np.array([e["c0"] for e in experiments])
    k = np.mean(v0 / np.prod(C ** orders, axis=1))
    print(f"k = {k:.4g}（單位 (mol/L)^{1 - sum(orders):.2f}/s）")
    plot_multi(C, v0, np.log(k), orders)
