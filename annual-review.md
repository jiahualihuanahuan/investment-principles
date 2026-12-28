# 年度回顾：每年 12 月底检查一次资产配置
# Annual Review: Check the Asset Allocation Once a Year, at the End of December

> 草稿，待审阅。本文整理**年度回顾规则**。Jenny 的观点：资产配置（asset allocation）是投资中最重要的单一决策，所以每年做一次结构化回顾，看配置本身是否仍然合理，而不是根据一年的涨跌去改方向。回顾只检查三件事：敞口（目标配置与实际偏离）、现金储备是否充足、风险资产能否跑赢通胀，并加上回报、夏普比率和有效前沿这几个衡量配置质量的指标。本文**不做技术分析、不做择时**：回顾结果不会触发任何基于价格走势的买卖（见 [底层信念](sections/core-beliefs.md)）。文中所有数字都是为说明计算方法而构造的**示例数据**，不是历史数据，也不代表任何产品的预期回报。
> *Draft for review. This note sets out the **annual review rule**. Jenny's view: asset allocation is the single most important investment decision, so a structured review is done once a year to check whether the allocation itself is still sound, not to change direction because of one year's ups and downs. The review checks three things: exposure (target allocation versus actual drift), whether the cash reserve is sufficient, and whether risk assets beat inflation, plus return, the Sharpe ratio and the efficient frontier as measures of allocation quality. This note uses **no technical analysis and no market timing**: the review never triggers a trade based on price patterns (see [Core Beliefs](sections/core-beliefs.md)). All numbers below are **illustrative data** built to show the calculations; they are not historical data and not expected returns of any product.*

---

## 一、为什么每年回顾一次
## Why Review Once a Year

- **配置决定大部分长期结果**：长期回报和风险主要由各类资产的目标比例（敞口）决定，而不是由某一年买在什么价位决定。所以回顾的对象是目标配置和实际偏离，不是价格。
  *Allocation drives most of the long-term result: long-run return and risk are set mainly by the target weights (exposure) across asset classes, not by the price paid in any single year. The review therefore looks at target weights and actual drift, not at prices.*
- **一年一次，固定在 12 月底**：频率低，避免日常盯盘带来的主观干扰。日常的再平衡仍按季度检查和阈值规则执行（见 [投资组合再平衡](rebalancing.md)）；年度回顾是在这之上做一次整体检查。
  *Once a year, fixed at the end of December: the low frequency avoids the subjective interference of watching markets daily. Ongoing rebalancing still follows the quarterly review and threshold rules (see [Portfolio Rebalancing](rebalancing.md)); the annual review is an overall check on top of that.*
- **一年的结果不等于配置好坏**：单一年份里，分散组合落后于表现最好的单一指数很常见。回顾记录差异，但不因为一年落后就推翻配置。
  *One year's result does not prove an allocation good or bad: in any single year it is common for a diversified portfolio to trail the best-performing single index. The review records the difference but does not overturn the allocation because of one year of lagging.*

---

## 二、年度回报：与各类资产的单一指数对比
## Annual Return: Compared with Single-Index Benchmarks

- **记录组合本年度总回报**：总回报包括价格变化和分配（分红、利息），并扣除费用。年度内有存入或取出时，用时间加权回报还是资金加权回报：**TBD**。
  *Record the portfolio's total return for the year: total return includes price change and distributions (dividends, interest), net of fees. When money was added or withdrawn during the year, whether to use a time-weighted or money-weighted return: **TBD**.*
- **与单一指数对比**：把组合回报与各类资产的代表性单一指数对比，例如 S&P 500、MSCI World、加拿大综合债券指数、黄金现货，并列出差异（百分点）。具体使用哪些指数、代码和币种（加元或美元）：**TBD**。
  *Compare with single indexes: compare the portfolio return with a representative single index for each asset class, for example the S&P 500, MSCI World, the Canadian aggregate bond index and gold spot, and list the differences (percentage points). Which exact indexes, tickers and currency (CAD or USD): **TBD**.*
- **差异只作记录**：组合低于某个股票指数，可能只是因为组合本来就持有债券和黄金；这不是调整配置的理由。
  *Differences are for the record: a portfolio below an equity index may simply reflect that it also holds bonds and gold; this is not a reason to change the allocation.*

---

## 三、风险调整指标：夏普比率
## Risk-Adjusted Measure: The Sharpe Ratio

```
夏普比率 Sharpe ratio = (年度回报 − 无风险利率) ÷ 年化波动率
Annualized volatility = 月度回报的标准差 × √12
```

- **无风险利率**：用 GIC 利率或短期国债（国库券）收益率。具体用哪一个、哪一个期限：**TBD**。
  *Risk-free rate: use a GIC rate or a short-term government (T-bill) yield. Which one, and which term: **TBD**.*
- **与基准比较**：用同样的无风险利率和同样的方法计算各基准指数的夏普比率，与组合对比。夏普比率衡量每承担一单位波动获得的超额回报；分散组合的夏普比率高于单一高波动资产，说明分散降低了波动。
  *Compare with benchmarks: compute each benchmark index's Sharpe ratio with the same risk-free rate and the same method, and compare with the portfolio. The Sharpe ratio measures excess return per unit of volatility; a diversified portfolio with a higher Sharpe ratio than a single volatile asset shows that diversification reduced volatility.*
- **波动率的计算窗口**：用本年度 12 个月的月度回报，还是更长的窗口：**TBD**。只用一年的数据时，夏普比率的估计误差很大，不宜单独据此下结论。
  *Volatility window: whether to use the year's 12 monthly returns or a longer window: **TBD**. With only one year of data, the Sharpe ratio is estimated with large error and should not be used alone to draw conclusions.*

---

## 四、有效前沿检查
## Efficient-Frontier Check

- **概念**：有效前沿（efficient frontier）是现代投资组合理论（Markowitz 均值-方差分析）中的学术概念：在给定的预期回报、波动率和相关性下，对每一个风险水平，找出预期回报最高的资产组合；这些组合连成的曲线就是有效前沿。相关概念见 [资本资产定价模型](capm.md)、[Black-Litterman 模型](black-litterman.md) 和 [资产配置与分散投资](asset-allocation.md)。
  *Concept: the efficient frontier is an academic concept from modern portfolio theory (Markowitz mean-variance analysis): given expected returns, volatilities and correlations, find, for each risk level, the mix of assets with the highest expected return; the curve formed by these mixes is the efficient frontier. Related concepts: [Capital Asset Pricing Model](capm.md), [Black-Litterman Model](black-litterman.md) and [Asset Allocation and Diversification](asset-allocation.md).*
- **检查方法**：用历史数据估算各类资产的波动率和相关性，把当前配置放进这个风险-回报平面，看它离前沿有多远。可以用两个距离衡量：在相同预期回报下，前沿组合的波动率比当前配置低多少；或在相同波动率下，前沿组合的预期回报比当前配置高多少。
  *How to check: estimate each asset class's volatility and correlations from historical data, place the current allocation on this risk-return plane, and see how far it is from the frontier. Two distances can be used: at the same expected return, how much lower the frontier mix's volatility is than the current allocation's; or at the same volatility, how much higher the frontier mix's expected return is.*
- **如果明显偏离**：评估是否需要微调**目标配置比例**。调整只针对敞口比例，不做技术分析择时，也不根据短期价格走势改变仓位。“明显偏离”的判定标准（例如波动率差距或夏普比率差距达到多少）：**TBD**。
  *If clearly off the frontier: evaluate whether to fine-tune the **target allocation weights**. Any change is only to exposure weights, with no technical-analysis timing and no change of positions based on short-term price moves. The threshold for "clearly off" (for example, how large a volatility or Sharpe gap): **TBD**.*
- **局限**：预期回报很难估计，历史波动率和相关性也会随时间变化；前沿对输入很敏感。所以前沿检查只是参考，不能单独决定目标配置。历史窗口长度和预期回报的取法：**TBD**。
  *Limits: expected returns are hard to estimate, and historical volatilities and correlations change over time; the frontier is sensitive to its inputs. The frontier check is therefore a reference only and cannot decide the target allocation by itself. Length of the historical window and how expected returns are chosen: **TBD**.*

---

## 五、三根柱子年度检查
## Annual Check of the Three Pillars

1. **敞口：实际配置偏离目标多少**：逐类资产计算实际权重减目标权重（绝对百分点）。按已定规则，流动资产偏离达到 **10 个绝对百分点**、私募 / 非流动资产偏离达到 **20 个绝对百分点**时恢复目标；默认每季度检查，优先用新增现金流调整，现金流不足时才卖出超配部分。见 [投资组合再平衡](rebalancing.md)。
   *Exposure: how far the actual allocation has drifted from target: for each asset class, compute actual weight minus target weight (absolute percentage points). Under the settled rule, restore targets when drift reaches **10 absolute percentage points** for liquid assets or **20 absolute percentage points** for private / illiquid assets; review quarterly by default, adjust with new cash flow first, and sell overweight positions only when cash flow is not enough. See [Portfolio Rebalancing](rebalancing.md).*
2. **现金储备是否充足**：应急金标准为 **3–6 个月**基本生活开支的现金。现金储备 ÷ 每月基本开支 = 可覆盖的月数。见 [投资前先打好地基](sections/before-you-invest.md) 和 [现金管理](cash-management.md)。
   *Whether the cash reserve is sufficient: the emergency fund standard is **3–6 months** of essential living expenses in cash. Cash reserve ÷ monthly essential spending = months covered. See [Before You Invest](sections/before-you-invest.md) and [Cash Management](cash-management.md).*
3. **风险资产能否跑赢通胀**：计算通胀调整后的实际回报。
   *Whether risk assets beat inflation: compute the inflation-adjusted real return.*

```
实际回报 = (1 + 名义回报) ÷ (1 + 通胀率) − 1
Real return = (1 + nominal return) ÷ (1 + inflation rate) − 1
```

   实际回报大于 0，表示跑赢通胀。使用哪一个 CPI 序列（例如加拿大 CPI 总指数）、以及“风险资产”按组合整体还是逐类资产判断、看一年还是多年：**TBD**。实际回报的算法见 [回报顺序风险](sequence-of-returns-risk.md) 第六节。
   *A real return above 0 means inflation was beaten. Which CPI series to use (for example, Canada's all-items CPI), and whether "risk assets" are judged for the portfolio as a whole or asset class by asset class, over one year or several: **TBD**. For the real-return formula, see section 6 of [Sequence of Returns Risk](sequence-of-returns-risk.md).*

---

## 六、Python 示例（示例数据）
## Python Example (Illustrative Data)

**示例设定**：三类资产——股票、债券、黄金；年初目标权重 60% / 30% / 10%，年内买入并持有。下面 12 个月的月度回报、基准回报、无风险利率 3.0% 和 CPI 2.4% 全部是虚构的示例数据，用固定随机种子生成，可复现。债券和黄金的基准在示例中直接用对应资产的回报代替。
*Example setup: three asset classes—equities, bonds and gold; target weights 60% / 30% / 10% at the start of the year, buy and hold during the year. The 12 monthly returns, benchmark returns, the 3.0% risk-free rate and the 2.4% CPI below are all fictional illustrative data, generated with a fixed random seed so they can be reproduced. In the example, the bond and gold benchmarks use the returns of the corresponding assets.*

```python
"""annual-review example: FICTIONAL data only / 示例数据。固定随机种子，结果可复现。"""
import numpy as np

ASSETS = ["股票 Equities", "债券 Bonds", "黄金 Gold"]
target = np.array([0.60, 0.30, 0.10])
rf = 0.030   # 示例无风险利率 / example risk-free rate
cpi = 0.024  # 示例 CPI / example CPI

# ---------- 示例：本年度 12 个月的月度回报（虚构） ----------
rng = np.random.default_rng(2026)
mu_m = np.array([0.0090, 0.0030, 0.0060])
vol_m = np.array([0.042, 0.014, 0.045])
corr = np.array([[1.0, 0.10, 0.05],
                 [0.10, 1.0, 0.20],
                 [0.05, 0.20, 1.0]])
cov_m = np.outer(vol_m, vol_m) * corr
monthly = rng.multivariate_normal(mu_m, cov_m, size=12)   # 股票、债券、黄金
sp500 = rng.normal(0.0100, 0.044, size=12)                 # S&P 500（示例）
msci = 0.85 * monthly[:, 0] + rng.normal(0.0005, 0.012, size=12)  # MSCI World（示例）

asset_annual = np.prod(1 + monthly, axis=0) - 1
sp500_annual = np.prod(1 + sp500) - 1
msci_annual = np.prod(1 + msci) - 1

# 组合：年初按目标权重 60/30/10 买入，年内不再平衡（买入并持有）
growth = target * np.cumprod(1 + monthly, axis=0)
port_value = growth.sum(axis=1)
port_monthly = np.concatenate([[port_value[0]], port_value[1:] / port_value[:-1]]) - 1
port_annual = port_value[-1] - 1
end_weights = growth[-1] / port_value[-1]

print("示例月度回报（%） Example monthly returns (%)")
print("月  股票    债券    黄金    S&P500  MSCIWorld  组合")
for m in range(12):
    print(f"{m+1:>2} " + " ".join(f"{x*100:7.2f}" for x in
          [monthly[m, 0], monthly[m, 1], monthly[m, 2], sp500[m], msci[m], port_monthly[m]]))

benchmarks = [
    ("S&P 500", sp500_annual, sp500),
    ("MSCI World", msci_annual, msci),
    ("加拿大综合债券 Canadian aggregate bond", asset_annual[1], monthly[:, 1]),
    ("黄金现货 Gold spot", asset_annual[2], monthly[:, 2]),
]

print("\n== 1. 年度回报 Annual return ==")
for a, r in zip(ASSETS, asset_annual):
    print(f"{a}: {r*100:.2f}%")
print(f"组合 Portfolio: {port_annual*100:.2f}%")
for b, r, _ in benchmarks:
    print(f"{b}: {r*100:.2f}%   组合减基准 diff: {(port_annual-r)*100:+.2f} pp")

print("\n== 2. Sharpe ==")
def sharpe(r_annual, rets_m):
    vol = rets_m.std(ddof=1) * np.sqrt(12)
    return (r_annual - rf) / vol, vol
sp, vp = sharpe(port_annual, port_monthly)
print(f"组合 Portfolio: 回报 {port_annual*100:.2f}%, 年化波动 {vp*100:.2f}%, Sharpe {sp:.3f}")
for b, r, series in benchmarks:
    s, v = sharpe(r, series)
    print(f"{b}: 回报 {r*100:.2f}%, 年化波动 {v*100:.2f}%, Sharpe {s:.3f}, 组合减基准 {sp-s:+.3f}")

print("\n== 3. 有效前沿 Efficient frontier (example) ==")
hist = rng.multivariate_normal(mu_m, cov_m, size=120)
cov_a = np.cov(hist, rowvar=False, ddof=1) * 12
exp_ret = np.array([0.070, 0.035, 0.050])
def stats(w):
    r = w @ exp_ret
    v = np.sqrt(w @ cov_a @ w)
    return r, v, (r - rf) / v
cur = end_weights
rc, vc, sc = stats(cur)
rt, vt, st = stats(target)
N = 200_000
W = rng.dirichlet(np.ones(3), size=N)
R = W @ exp_ret
V = np.sqrt(np.einsum("ij,jk,ik->i", W, cov_a, W))
S = (R - rf) / V
best = S.argmax()
gmv = V.argmin()
same = np.abs(R - rc) <= 0.0005
minv = V[same].min()
samev = np.abs(V - vc) <= 0.0005
maxr = R[samev].max()
print("年化波动率 annualized vol: " + ", ".join(f"{a} {np.sqrt(cov_a[i,i])*100:.2f}%" for i, a in enumerate(ASSETS)))
cc = np.corrcoef(hist, rowvar=False)
print(f"相关性 corr: 股债 {cc[0,1]:.2f}, 股金 {cc[0,2]:.2f}, 债金 {cc[1,2]:.2f}")
print("示例预期回报 assumed expected returns: " + ", ".join(f"{a} {e*100:.2f}%" for a, e in zip(ASSETS, exp_ret)))
print("当前配置 current weights: " + ", ".join(f"{w*100:.2f}%" for w in cur))
print(f"当前配置: 预期回报 {rc*100:.2f}%, 波动 {vc*100:.2f}%, Sharpe {sc:.3f}")
print("目标配置 target weights: " + ", ".join(f"{w*100:.2f}%" for w in target))
print(f"目标配置: 预期回报 {rt*100:.2f}%, 波动 {vt*100:.2f}%, Sharpe {st:.3f}")
print("全局最小方差组合 GMV: 权重 " + ", ".join(f"{w*100:.2f}%" for w in W[gmv]) + f"; 预期回报 {R[gmv]*100:.2f}%, 波动 {V[gmv]*100:.2f}%")
print("最大 Sharpe 组合 max-Sharpe: 权重 " + ", ".join(f"{w*100:.2f}%" for w in W[best]) + f"; 预期回报 {R[best]*100:.2f}%, 波动 {V[best]*100:.2f}%, Sharpe {S[best]:.3f}")
print(f"相同预期回报下前沿最低波动 min vol at same return: {minv*100:.2f}%  (当前多出 {(vc-minv)*100:.2f} pp)")
print(f"相同波动下前沿最高预期回报 max return at same vol: {maxr*100:.2f}%  (当前少 {(maxr-rc)*100:.2f} pp)")
print(f"Sharpe 差距: 当前 {sc:.3f} vs 最大 {S[best]:.3f}, 差 {S[best]-sc:.3f}")

print("\n== 4. 三根柱子 Three pillars ==")
drift = cur - target
for a, t, c, d in zip(ASSETS, target, cur, drift):
    print(f"{a}: 目标 {t*100:.2f}%, 实际 {c*100:.2f}%, 偏离 {d*100:+.2f} pp, 阈值 10 pp, {'达到阈值' if abs(d) >= 0.10 else '未达阈值'}")
monthly_need = 4000
cash_amt = 20000
print(f"现金储备: {cash_amt} / 每月基本开支 {monthly_need} = {cash_amt/monthly_need:.2f} 个月 (标准 3-6 个月)")
real = (1 + port_annual) / (1 + cpi) - 1
print(f"组合实际回报 real return: (1+{port_annual*100:.2f}%)/(1+{cpi*100:.2f}%)-1 = {real*100:.2f}%")
for a, r in zip(ASSETS, asset_annual):
    print(f"{a} 实际回报: {((1+r)/(1+cpi)-1)*100:.2f}%")
```

**实际运行输出 / Actual output from running the code:**

```text
示例月度回报（%） Example monthly returns (%)
月  股票    债券    黄金    S&P500  MSCIWorld  组合
 1    2.89    3.15    3.53   -1.28    5.58    3.03
 2    1.44    0.26   -6.27   -1.01    5.05    0.31
 3    2.53    0.78    1.52    3.23    4.14    1.91
 4    4.09   -0.29    0.68    4.86    4.52    2.47
 5    0.66    0.10    1.00    1.90   -0.19    0.53
 6    0.20   -0.26    3.82   -1.76    1.41    0.40
 7   -4.37    0.93    2.91   -2.63   -4.20   -2.16
 8   -0.95    0.27   -1.94    7.35   -0.79   -0.69
 9    7.18    1.14   -4.60    3.61    5.80    4.21
10   -5.86   -0.44   -3.59    4.17   -4.59   -4.09
11    7.94   -0.38    3.95   10.61    8.34    5.08
12   -4.18   -1.05   -3.09   -2.59   -4.17   -3.19

== 1. 年度回报 Annual return ==
股票 Equities: 11.03%
债券 Bonds: 4.22%
黄金 Gold: -2.74%
组合 Portfolio: 7.61%
S&P 500: 28.70%   组合减基准 diff: -21.09 pp
MSCI World: 21.73%   组合减基准 diff: -14.12 pp
加拿大综合债券 Canadian aggregate bond: 4.22%   组合减基准 diff: +3.39 pp
黄金现货 Gold spot: -2.74%   组合减基准 diff: +10.35 pp

== 2. Sharpe ==
组合 Portfolio: 回报 7.61%, 年化波动 9.91%, Sharpe 0.465
S&P 500: 回报 28.70%, 年化波动 14.62%, Sharpe 1.758, 组合减基准 -1.293
MSCI World: 回报 21.73%, 年化波动 15.48%, Sharpe 1.210, 组合减基准 -0.744
加拿大综合债券 Canadian aggregate bond: 回报 4.22%, 年化波动 3.76%, Sharpe 0.324, 组合减基准 +0.141
黄金现货 Gold spot: 回报 -2.74%, 年化波动 12.41%, Sharpe -0.463, 组合减基准 +0.928

== 3. 有效前沿 Efficient frontier (example) ==
年化波动率 annualized vol: 股票 Equities 13.99%, 债券 Bonds 5.32%, 黄金 Gold 16.91%
相关性 corr: 股债 -0.00, 股金 -0.12, 债金 0.31
示例预期回报 assumed expected returns: 股票 Equities 7.00%, 债券 Bonds 3.50%, 黄金 Gold 5.00%
当前配置 current weights: 61.91%, 29.06%, 9.04%
当前配置: 预期回报 5.80%, 波动 8.83%, Sharpe 0.317
目标配置 target weights: 60.00%, 30.00%, 10.00%
目标配置: 预期回报 5.75%, 波动 8.61%, Sharpe 0.319
全局最小方差组合 GMV: 权重 12.86%, 85.65%, 1.49%; 预期回报 3.97%, 波动 4.96%
最大 Sharpe 组合 max-Sharpe: 权重 54.84%, 24.42%, 20.75%; 预期回报 5.73%, 波动 8.32%, Sharpe 0.328
相同预期回报下前沿最低波动 min vol at same return: 8.39%  (当前多出 0.44 pp)
相同波动下前沿最高预期回报 max return at same vol: 5.91%  (当前少 0.11 pp)
Sharpe 差距: 当前 0.317 vs 最大 0.328, 差 0.011

== 4. 三根柱子 Three pillars ==
股票 Equities: 目标 60.00%, 实际 61.91%, 偏离 +1.91 pp, 阈值 10 pp, 未达阈值
债券 Bonds: 目标 30.00%, 实际 29.06%, 偏离 -0.94 pp, 阈值 10 pp, 未达阈值
黄金 Gold: 目标 10.00%, 实际 9.04%, 偏离 -0.96 pp, 阈值 10 pp, 未达阈值
现金储备: 20000 / 每月基本开支 4000 = 5.00 个月 (标准 3-6 个月)
组合实际回报 real return: (1+7.61%)/(1+2.40%)-1 = 5.09%
股票 Equities 实际回报: 8.43%
债券 Bonds 实际回报: 1.78%
黄金 Gold 实际回报: -5.02%
```

### 示例结果解读
### Reading the Example Results

- **年度回报**：组合 **7.61%**。与基准的差异：S&P 500（28.70%）**−21.09** 个百分点，MSCI World（21.73%）**−14.12** 个百分点，加拿大综合债券（4.22%）**+3.39** 个百分点，黄金现货（−2.74%）**+10.35** 个百分点。组合落后股票指数，主要因为示例中股票指数本身涨得多，而组合还持有债券和黄金。
  *Annual return: the portfolio returned **7.61%**. Differences versus benchmarks: S&P 500 (28.70%) **−21.09** pp, MSCI World (21.73%) **−14.12** pp, Canadian aggregate bond (4.22%) **+3.39** pp, gold spot (−2.74%) **+10.35** pp. The portfolio trails the equity indexes mainly because, in the example, those indexes rose a lot while the portfolio also holds bonds and gold.*
- **夏普比率**：组合 **0.465**（年化波动 9.91%）；S&P 500 1.758，MSCI World 1.210，加拿大综合债券 0.324，黄金现货 −0.463。示例中股票指数这一年回报特别高，所以组合夏普比率低于它们；组合高于债券和黄金两个基准。
  *Sharpe ratio: portfolio **0.465** (annualized volatility 9.91%); S&P 500 1.758, MSCI World 1.210, Canadian aggregate bond 0.324, gold spot −0.463. In the example the equity indexes had an unusually strong year, so the portfolio's Sharpe ratio is below theirs; it is above the bond and gold benchmarks.*
- **有效前沿**：当前配置（61.91% / 29.06% / 9.04%）的示例预期回报 5.80%、波动 8.83%、夏普 0.317。相同预期回报下，前沿最低波动为 8.39%，当前配置多出 **0.44** 个百分点；相同波动下，前沿最高预期回报为 5.91%，当前配置少 **0.11** 个百分点。最大夏普组合的夏普为 0.328，只比当前高 0.011。差距很小，示例中看不出“明显偏离”，因此不调整目标配置（判定标准仍为 **TBD**）。
  *Efficient frontier: the current allocation (61.91% / 29.06% / 9.04%) has an example expected return of 5.80%, volatility of 8.83% and Sharpe of 0.317. At the same expected return, the lowest frontier volatility is 8.39%, so the current allocation is **0.44** pp higher; at the same volatility, the highest frontier expected return is 5.91%, so the current allocation is **0.11** pp lower. The maximum-Sharpe mix has a Sharpe of 0.328, only 0.011 above the current one. The gaps are small and the example shows no "clear" deviation, so the target allocation is not changed (the threshold remains **TBD**).*
- **三根柱子**：股票偏离 **+1.91**、债券 **−0.94**、黄金 **−0.96** 个百分点，均未达到 10 个百分点的流动资产阈值。现金储备 $20,000 ÷ 每月基本开支 $4,000 = **5.00** 个月，在 3–6 个月范围内。组合实际回报 (1 + 7.61%) ÷ (1 + 2.40%) − 1 = **5.09%**，跑赢通胀；分类看，股票 8.43%、债券 1.78%、黄金 −5.02%。
  *Three pillars: drift is **+1.91** pp for equities, **−0.94** pp for bonds and **−0.96** pp for gold, all below the 10 pp liquid-asset threshold. Cash reserve $20,000 ÷ monthly essential spending $4,000 = **5.00** months, within the 3–6 month range. Portfolio real return (1 + 7.61%) ÷ (1 + 2.40%) − 1 = **5.09%**, ahead of inflation; by asset, equities 8.43%, bonds 1.78%, gold −5.02%.*
- **示例结论**：来年目标配置不变；本年度没有达到再平衡阈值，不因年度回顾交易。
  *Example conclusion: target allocation unchanged for next year; no rebalancing threshold was reached this year, and the annual review triggers no trade.*

---

## 七、年度回顾模板（每年 12 月底）
## Annual Review Template (End of December Each Year)

```markdown
# 年度回顾 Annual Review —— 年份 Year: ____

## 1. 回报 Return
| 项目 Item | 年度回报 Annual return |
|---|---:|
| 组合 Portfolio | ____% |
| S&P 500 | ____% |
| MSCI World | ____% |
| 加拿大综合债券 Canadian aggregate bond | ____% |
| 黄金现货 Gold spot | ____% |

组合减各基准（百分点）Portfolio minus each benchmark (pp): ____

## 2. 夏普比率 Sharpe ratio
无风险利率 Risk-free rate: ____%（来源 source: ____，TBD）
组合 Portfolio: ____；各基准 Benchmarks: ____

## 3. 通胀后实际回报 Inflation-adjusted real return
CPI: ____%（序列 series: ____，TBD）
实际回报 Real return = (1 + 名义回报) ÷ (1 + CPI) − 1 = ____%
是否跑赢通胀 Beat inflation? 是 / 否 Yes / No

## 4. 配置偏离 Allocation drift
| 资产 Asset | 目标 Target | 实际 Actual | 偏离 Drift (pp) | 阈值 Threshold | 是否达到 Reached? |
|---|---:|---:|---:|---:|---|
| ____ | ____% | ____% | ____ | 10 pp（流动 liquid）/ 20 pp（非流动 illiquid） | ____ |

## 5. 现金储备 Cash reserve
现金储备 ÷ 每月基本开支 = ____ 个月 months（标准 standard 3–6）
是否充足 Sufficient? 是 / 否 Yes / No

## 6. 有效前沿 Efficient frontier
当前配置与前沿的距离 Distance to frontier: ____（判定标准 threshold: TBD）

## 7. 来年是否调整及理由 Adjust next year? Why?
目标配置是否调整 Change target allocation? 是 / 否 Yes / No
理由 Reason: ____
（只调整敞口比例；不做技术分析择时。Only exposure weights are adjusted; no technical-analysis timing.）
```

---

## 八、说明
## Notes

- 本文所有数值演算都是**示例数据**，不是历史数据，也不代表任何产品的未来表现。
  *All numerical examples in this note are **illustrative data**, not historical data, and do not represent the future performance of any product.*
- 标为 **TBD** 的项目：总回报用时间加权还是资金加权；基准指数、代码与币种；无风险利率用 GIC 还是国债收益率及期限；夏普比率的波动率窗口；有效前沿的历史窗口和预期回报取法；“明显偏离”前沿的判定标准；CPI 序列的选择，以及风险资产跑赢通胀按整体还是逐类、按一年还是多年判断。
  *Items marked **TBD**: time-weighted versus money-weighted total return; benchmark indexes, tickers and currency; GIC versus government yield and term for the risk-free rate; the volatility window for the Sharpe ratio; the historical window and expected-return choice for the efficient frontier; the threshold for being "clearly off" the frontier; the CPI series, and whether risk assets beating inflation is judged for the whole portfolio or by asset class, over one year or several.*
- 本文不含个人持仓或配置比例；示例中的 60/30/10 是虚构的。
  *This note contains no personal holdings or allocation weights; the 60/30/10 in the example is fictional.*

参考 / References：[底层信念](sections/core-beliefs.md)、[资产配置与分散投资](asset-allocation.md)、[投资组合再平衡](rebalancing.md)、[现金管理](cash-management.md)、[资本资产定价模型](capm.md)、[Black-Litterman 模型](black-litterman.md)、[回报顺序风险](sequence-of-returns-risk.md)。

---

> 信息整理，不是买卖建议。
> *Information summary, not buy/sell advice.*

[返回 README](README.md)
