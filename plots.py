import numpy as np
import matplotlib.pyplot as plt
from kinetics import simulate
from order import r_squared

def plot_single(t, A, k, order):
    fig, ax = plt.subplots(2, 3, figsize=(13, 7))
    T = np.linspace(0, t[-1], 200)
    ax[0, 0].plot(t, A, "o", T, simulate(T, k, A[0], order), "-")
    ax[0, 0].set_title("Data vs model")
    ax[0, 0].set_xlabel("Time (s)")
    ax[0, 0].set_ylabel("[A] (mol/L)")
    for f in (0.5, 1, 2):
        ax[0, 1].plot(T, simulate(T, k, f * A[0], order), label=f"[A]0={f * A[0]:g}")
    ax[0, 1].set_title("Effect of [A]0")
    ax[0, 1].set_xlabel("Time (s)")
    ax[0, 1].set_ylabel("[A] (mol/L)")
    ax[0, 1].legend()
    ax[0, 2].axis("off")
    panels = [(A, "[A]", "[A] (mol/L)"),
              (np.log(A), "ln[A]", "ln([A] / (mol/L))"),
              (1 / A, "1/[A]", "1/[A] (L/mol)")]
    for i, (y, name, label) in enumerate(panels):
        fit = np.polyval(np.polyfit(t, y, 1), t)       # 擬合直線上的值
        ax[1, i].plot(t, y, "o", t, fit, "-")
        ax[1, i].set_title(f"{name} vs t")
        ax[1, i].set_xlabel("Time (s)")
        ax[1, i].set_ylabel(label)
        # 在圖上標示 R²；右邊那張是上升的線，文字放左上角
        x_pos, align = (0.05, "left") if i == 2 else (0.95, "right")
        ax[1, i].text(x_pos, 0.92, f"R² = {r_squared(y, fit):.5f}",
                      transform=ax[1, i].transAxes, ha=align)
    plt.tight_layout()
    plt.savefig("single_result.png", dpi=150)
    plt.show()

def plot_multi(C, v, lnk, orders):
    p = len(orders)
    fig, ax = plt.subplots(1, p + 1, figsize=(4.5 * (p + 1), 4))
    logC = np.log(C)
    for i in range(p):
        # 扣掉其他反應物的影響，只看第 i 個
        y = np.log(v) - lnk - logC @ orders + logC[:, i] * orders[i]
        x = logC[:, i]
        ax[i].plot(x, y, "o", x, orders[i] * x, "-")
        name = chr(65 + i)
        ax[i].set_title(f"log-log: {name}, order={orders[i]:.2f}")
        ax[i].set_xlabel(f"ln([{name}]0 / (mol/L))")
        ax[i].set_ylabel("ln(adjusted rate / k)")
    pred = np.exp(lnk + logC @ orders)
    ax[p].plot(v, pred, "o", v, v, "--")
    ax[p].set_title("Predicted vs measured rate")
    ax[p].set_xlabel("Measured rate (mol/(L·s))")
    ax[p].set_ylabel("Predicted rate (mol/(L·s))")
    r2 = r_squared(np.log(v), lnk + logC @ orders)     # 與終端機的 R² 相同
    ax[p].text(0.05, 0.92, f"R² = {r2:.5f}", transform=ax[p].transAxes)
    plt.tight_layout()
    plt.savefig("multi_result.png", dpi=150)
    plt.show()