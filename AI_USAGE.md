# AI 工具使用紀錄

## 使用工具
Claude（Anthropic），使用期間 2026/12/29–12/30

## AI 協助內容
程式碼、原理解釋、除錯、文件、投影片與影片講稿

## 採用與驗證方式
- 依步驟建立程式檔並在自己的電腦執行
- 單一反應物模擬數據：確認得到 1 級、k = 0.05005
- 兩個反應物模擬數據：確認得到 1 級與 2 級
- 碘鐘數據：和手算結果比較（0.877／0.937 級、k = 1.75×10⁻³）
- 配方：和手算取量比較（手算 2.36 mL，程式 2.40 mL）

## 我提出的修改與判斷
- 指出 AI 給的測試數據在實驗上無法量測
- 要求應用到碘鐘實驗，並能反推配方
- 要求投影片補上公式、莫耳數比與實驗原理

重要對話截圖詳見 [ai_usage 資料夾](ai_usage/)。

## 一、提出作業要求

![對話截圖](ai_usage/01.png)

## 二、AI 指出的問題與建議架構

![對話截圖](ai_usage/02.png)

![對話截圖](ai_usage/06.png)

## 三、追問與修正方法

![對話截圖](ai_usage/03.png)

![對話截圖](ai_usage/04.png)

![對話截圖](ai_usage/05.png)

![對話截圖](ai_usage/07.png)

![對話截圖](ai_usage/08.png)

> 上面的截圖是初版的中央差分法；新版改用相鄰兩點的速率與幾何平均濃度，實驗級數為 1.000。

## 四、追問簡報內容

### 檔案功能頁要講清楚

**我的提問：** 這一頁要講清楚一點：在 input_data 中，何謂錯誤資料？在 order.py 中，那三種方法是什麼意思（解釋概念）？碘鐘與秒錶實驗原理簡述、目標變色時間反推配方原理。

![對話截圖](ai_usage/09.png)

**AI 回覆重點：**

- 加了 4 頁投影片：什麼是錯誤資料（8 種情況，附例子和原因）、三種方法的概念、碘鐘與秒錶實驗原理、由目標變色時間反推配方的原理。

### 三種判別方法

**我的提問：** 積分法要寫有哪幾張圖；微分法：為什麼 ln 速率對 ln 濃度的斜率就是級數，請以公式佐證；初速率法概念講得很不清楚。

![對話截圖](ai_usage/10.png)

**AI 回覆重點：**

- 積分法：[A]、ln[A]、1/[A] 對時間三張圖，哪一張是直線就是幾級。
- 微分法：v = k[A]ⁿ 兩邊取 ln，得 ln v = ln k + n ln[A]，和 y = b + ax 同樣形式，所以斜率就是 n。
- 初速率法：一次只改一種濃度，兩組相除。A 加倍時速率變 1.837 倍，所以 m = 0.877；B 同理得 n = 0.937。

### 碘鐘的莫耳數比

**我的提問：** 要寫出莫耳數比、消耗速率比等式。

![對話截圖](ai_usage/11.png)

**AI 回覆重點：**

- S₂O₈²⁻ + 2I⁻ → 2SO₄²⁻ + I₂，v = −Δ[S₂O₈²⁻]/Δt = −½ Δ[I⁻]/Δt = ½ Δ[SO₄²⁻]/Δt = Δ[I₂]/Δt
- I₂ + 2S₂O₃²⁻ → 2I⁻ + S₄O₆²⁻
- 消耗的 S₂O₈²⁻ : S₂O₃²⁻ = 1 : 2，所以 Δc = ½ × 0.0005 = 0.00025 M

### 實驗原理與幾何平均

**我的提問：** 實驗原理用我給的那一頁圖說明；解釋幾何平均概念。

![對話截圖](ai_usage/12.png)

![對話截圖](ai_usage/13.png)

**AI 回覆重點：**

- 碘鐘原理頁換成實驗課的實驗原理圖。
- 算術平均看「差多少」的中間，幾何平均 √(a×b) 看「差幾倍」的中間。二級反應中 [A] 從 1 降到 0.5，幾何平均算出 0.50k，和真值相同；算術平均算出 0.56k。

## 從零完成專題的步驟手冊

照順序做。每一步都有「怎麼確認成功」。已經做完的步驟可以跳過。

### 步驟 0：安裝工具
1. 到 python.org 安裝 Python 3。
2. 到 code.visualstudio.com 安裝 VS Code，再安裝 Python 擴充功能。
3. 建立資料夾「計程報告」，用 VS Code 的 File → Open Folder 打開。
4. 開終端機（Terminal → New Terminal），執行：

```
python3 -m pip install numpy matplotlib
```

### 步驟 1：建立檔案
建立 `requirements.txt`，內容兩行：

```
numpy
matplotlib
```

接下來依序建立各個 `.py` 檔。每個檔案貼上後按 Cmd + S 存檔。全部建好之前先不要執行。

### 步驟 2：`input_data.py`
功能：讀取並檢查輸入資料

```python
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
```

### 步驟 3：`order.py`
功能：判別反應級數：R² 法、微分法、初速率法

```python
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
```

### 步驟 4：`kinetics.py`
功能：速率常數、半衰期、濃度模擬

```python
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
```

### 步驟 5：`plots.py`
功能：畫圖並存檔

```python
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
```

### 步驟 6：`clock.py`
功能：碘鐘與秒錶實驗

```python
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
```

### 步驟 7：`main.py`
功能：主流程，呼叫以上模組

```python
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
```

### 步驟 8：`recipe.py`
功能：由目標變色時間反推配方（獨立執行）

```python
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
```

### 步驟 9：測試
執行時點到指定的分頁，按 ▷，再點終端機輸入。看到圖表後要關掉視窗，程式才會結束。

**(a) 單一反應物**（`main.py`）
依序輸入 `1`、`1`、`1`、`0 10 20 30 40 50`、`1.000 0.607 0.368 0.223 0.135 0.082`。
成功：1 級，實驗級數 1.000，k = 0.05005，半衰期 13.85 s，產生 `single_result.png`。

**(b) 兩個反應物**（`main.py`）
輸入 `1`、`2`、`3`，再依序輸入三組（時間都是 `0 1 2`）：

| 組 | [A]0 | [B]0 | [A] |
|---|---|---|---|
| 1 | 0.1 | 0.1 | 0.100 0.099 0.098 |
| 2 | 0.2 | 0.1 | 0.200 0.198 0.196 |
| 3 | 0.1 | 0.2 | 0.100 0.096 0.092 |

成功：A 1.000 級，B 2.000 級。把 `multi_result.png` 改名為 `multi_sim.png`。

**(c) 碘鐘**（`main.py`）
輸入 `2`、`2`、`3`，每組依序輸入：

| 組 | [A]0 | [B]0 | Δc | 時間 |
|---|---|---|---|---|
| 1 | 0.02 | 0.04 | 0.00025 | 90 90 |
| 2 | 0.04 | 0.04 | 0.00025 | 50 48 |
| 3 | 0.02 | 0.08 | 0.00025 | 46 48 |

成功：A 0.877 級、B 0.937 級，k = 0.001755，產生 `multi_result.png`。

**(d) 配方**（`recipe.py`）
第一題按 Enter，第二題輸入 `40`。成功：K2S2O8 2.40 mL，預測 40.1 s。

**(e) 錯誤輸入**
把濃度數據中的一個值改成負數。成功：顯示錯誤原因並要求重新輸入。

### 步驟 10：文件
把 `README.md`、`DEVELOPMENT.md`、`AI_USAGE.md` 放進資料夾，填完所有「請補充」「請填寫」的地方。

### 步驟 11：上傳 GitHub
1. 建立 Public repository。
2. Add file → Upload files，上傳 7 個 `.py`、3 個 `.md`、`requirements.txt`、3 張 `.png`，以及 `ai_usage` 資料夾。
3. 不要上傳 `__pycache__` 和實驗報告 PDF。
4. 用無痕視窗確認打得開、圖片有顯示。

### 步驟 12：影片
照 `影片講稿.md` 錄製，上傳到 NTU COOL。

**期限：GitHub 和影片都是 12/31 中午前；同儕觀摩評分是 1/7 中午前。**
