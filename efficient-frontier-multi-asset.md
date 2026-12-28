# 多资产有效前沿：超越传统股债二维
# Multi-Asset Efficient Frontier: Beyond the Traditional Stock–Bond Plane

> 草稿，待审阅。本文用**历史**月度总回报，对一个多资产宇宙（3 个月期美国国库券、美股、行业板块 ETF、黄金、白银、比特币、加拿大、全球股票、美国 REIT）做 Markowitz 均值-方差优化，画出只做多、满仓（不做空、不加杠杆）的有效前沿，给出年化波动率 10%、15%、20%、25% 处的最大期望回报与权重，并与传统「S&P 500 + 美国综合债券」两资产前沿比较。所有结果都是**历史样本**，不是预测，也不是目标配置。本文只做敞口（比例）分析：本仓库禁止技术分析与择时（见 [底层信念](sections/core-beliefs.md)），本文结果不触发任何交易，也不改变既有目标配置。概念背景见 [年度回顾](annual-review.md)、[资本资产定价模型](capm.md)、[Black-Litterman 模型](black-litterman.md) 和 [资产配置五档](asset-allocation-tiers.md)。
> *Draft for review. This note uses **historical** monthly total returns to run Markowitz mean-variance optimization on a multi-asset universe (3-month US T-bills, US equities, sector ETFs, gold, silver, Bitcoin, Canada, global equities, US REITs). It traces the long-only, fully invested efficient frontier (no shorting, no leverage), reports the maximum expected return and weights at annualized volatilities of 10%, 15%, 20% and 25%, and compares it with the traditional two-asset "S&P 500 + US aggregate bond" frontier. Every result is a **historical sample**, not a forecast and not a target allocation. This is exposure (weight) analysis only: the repository bans technical analysis and market timing (see [Core Beliefs](sections/core-beliefs.md)); nothing here triggers a trade or changes the existing target allocation. Background: [Annual Review](annual-review.md), [CAPM](capm.md), [Black-Litterman](black-litterman.md) and [Asset Allocation Tiers](asset-allocation-tiers.md).*

---

## 一、结论先看
## Key Results First

- **主样本（含比特币，2014-10 至 2026-11，146 个月）**：年化波动率 ≤ 20% 时，最大期望回报（年化算术平均）为 **25.40%**。权重：科技 XLK 46.2%、黄金 GLD 22.7%、比特币 18.8%、医疗 XLV 11.3%、公用事业 XLU 1.0%；其余 13 个资产为 0。
  *Main window (with Bitcoin, 2014-10 to 2026-11, 146 months): at annualized volatility ≤ 20%, the maximum expected return (annualized arithmetic mean) is **25.40%**. Weights: technology XLK 46.2%, gold GLD 22.7%, Bitcoin 18.8%, health care XLV 11.3%, utilities XLU 1.0%; the other 13 assets are 0.*
- **同一波动率下，股债前沿只有 13.68%**（即 100% S&P 500，其波动率 14.76%），多资产前沿高出 **11.72 个百分点**。但这个差距主要来自样本期内科技股和比特币的极高历史回报，不能当作未来优势。
  *At the same volatility the stock–bond frontier gives only 13.68% (100% S&P 500, whose volatility is 14.76%), so the multi-asset frontier is **11.72 percentage points** higher. Most of that gap comes from the very high historical returns of technology stocks and Bitcoin in this sample; it is not a future advantage.*
- **去掉比特币后**（同一时期），20% 波动率处的最大期望回报降到 **20.26%**，其中 XLK 占 97.3%。较长样本（不含比特币，2008-07 至 2026-11）在 20% 处为 **17.70%**，而且是 100% XLK。
  *Without Bitcoin (same months), the maximum expected return at 20% volatility falls to **20.26%**, with 97.3% in XLK. In the longer window (no Bitcoin, 2008-07 to 2026-11) it is **17.70%** at 20%, and that portfolio is 100% XLK.*
- **稀疏性**：每个前沿组合只有 4–6 个资产权重不为零，宽基指数（S&P 500、MSCI World、加拿大）几乎总是 0。这是均值-方差优化的典型表现：它把权重集中到样本内表现最好的少数资产上。
  *Sparsity: each frontier portfolio has only 4–6 non-zero weights, and broad indexes (S&P 500, MSCI World, Canada) are almost always 0. This is typical of mean-variance optimization: it concentrates weights in the few assets that did best in the sample.*

---

## 二、资产宇宙与数据来源
## Asset Universe and Data Sources

**数据源选择：TBD（待 Jenny 确认）。** 下表是本次实际使用的代理。
***Data source choice: TBD (Jenny to confirm).** The table lists the proxies actually used here.*

| 类别 / Category | 使用的代码 / Ticker used | 说明 / Note | 数据起点 / First data |
|---|---|---|---|
| 无风险资产 / Risk-free | FRED TB3MS | 3 个月期美国国库券二级市场利率，月平均，年化百分比；只用 3 个月以内的短期国债，不用中长期债券。月回报按 TB3MS ÷ 12 近似 / 3-month US T-bill secondary market rate, monthly average, percent per year; only T-bills of 3 months or less, no longer bonds. Monthly return approximated as TB3MS ÷ 12 | 1934-01 |
| 美股 / US equity | ^SP500TR | S&P 500 总回报指数 / S&P 500 Total Return index | 1990-01 |
| 美股 / US equity | QQQ | Nasdaq 100 ETF，复权价含分红 / Nasdaq 100 ETF, adjusted close incl. distributions | 1999-03 |
| 行业板块 / Sectors | XLK, XLV, XLF, XLE, XLP, XLY, XLI, XLU, XLB | Select Sector SPDR：科技、医疗、金融、能源、必需消费、可选消费、工业、公用事业、材料 / technology, health care, financials, energy, staples, discretionary, industrials, utilities, materials | 1998-12 |
| 黄金 / Gold | GLD | 实物黄金 ETF，作为黄金现货的代理（扣费用）/ physically backed gold ETF as a proxy for gold spot (net of fees) | 2004-11 |
| 白银 / Silver | SLV | 实物白银 ETF，作为白银现货的代理（扣费用）/ physically backed silver ETF as a proxy for silver spot (net of fees) | 2006-04 |
| 加密 / Crypto | BTC-USD | 比特币美元价格 / Bitcoin in USD | 2014-09 |
| 加拿大 / Canada | XIC.TO | iShares Core S&P/TSX Capped Composite ETF，复权价；加元计价，用 CADUSD=X 换成美元 / adjusted close; priced in CAD, converted to USD with CADUSD=X | 2001-02 |
| 全球 / Global | URTH（主样本）/ VT（较长样本） | URTH 跟踪 MSCI World，2012-01 起；较长样本改用 VT（全球全市场，2008-06 起），因为 URTH 历史太短 / URTH tracks MSCI World from 2012-01; the longer window uses VT (global all-cap, from 2008-06) because URTH is too short | 2012-01 / 2008-06 |
| 房地产 / REIT | VNQ | 美国 REIT ETF / US REIT ETF | 2004-09 |
| 仅用于对比 / Comparison only | AGG | 美国综合债券 ETF；债券只出现在股债二维对比中，不进入多资产宇宙 / US aggregate bond ETF; bonds appear only in the stock–bond comparison, not in the multi-asset universe | 2003-09 |

- 价格来自 Yahoo Finance（yfinance，`auto_adjust=True`），与仓库中 `commodities_analysis.py` 的取数方式相同；TB3MS 来自 FRED。下载日期 2026-12-28。
  *Prices come from Yahoo Finance (yfinance, `auto_adjust=True`), the same method as `commodities_analysis.py` in this repository; TB3MS comes from FRED. Downloaded on 2026-12-28.*
- 黄金、白银也可以用期货 GC=F / SI=F（2000-08 起）代替 ETF，结果会略有不同：**TBD**。
  *Gold and silver could instead use futures GC=F / SI=F (from 2000-08); results would differ slightly: **TBD**.*

### 样本期
### Sample Periods

- **频率**：月度。月末价 = 该日历月最后一个可得收盘价；2026 年 12 月尚未结束，剔除。月回报 = 本月末 ÷ 上月末 − 1。
  *Frequency: monthly. Month-end price = last available close in the calendar month; December 2026 is unfinished and excluded. Monthly return = this month-end ÷ previous month-end − 1.*
- **主样本（含比特币）**：月回报 **2014-10 至 2026-11，共 146 个月**。比特币 2014-09-17 才开始有数据，所以从 2014 年 10 月的回报开始。
  *Main window (with Bitcoin): monthly returns **2014-10 to 2026-11, 146 months**. Bitcoin data start on 2014-09-17, so the first return used is October 2014.*
- **较长样本（不含比特币）**：月回报 **2008-07 至 2026-11，共 221 个月**。剔除比特币和 URTH，加入 VT；起点由 VT 决定（2008-06-26 上市）。
  *Longer window (without Bitcoin): monthly returns **2008-07 to 2026-11, 221 months**. Bitcoin and URTH are excluded and VT is added; the start is set by VT (listed 2008-06-26).*
- **无风险利率**：样本期内 TB3MS 的平均值。主样本 **2.08%**，较长样本 **1.42%**。
  *Risk-free rate: average TB3MS over the sample months. Main window **2.08%**, longer window **1.42%**.*

---

## 三、方法
## Method

- **期望收益**：月回报的算术平均 × 12。**波动率**：月回报样本标准差（ddof = 1）× √12。**协方差**：月回报样本协方差 × 12。
  *Expected return: arithmetic mean of monthly returns × 12. Volatility: sample standard deviation (ddof = 1) of monthly returns × √12. Covariance: sample covariance of monthly returns × 12.*
- **算术与几何**：算术平均高于几何（复合）年化回报，波动越大差距越大。例如主样本比特币算术平均 65.34%，几何年化 51.27%。优化用的是算术平均。
  *Arithmetic vs geometric: the arithmetic mean exceeds the geometric (compound) annual return, and the gap grows with volatility. For example, Bitcoin in the main window: arithmetic 65.34%, geometric 51.27%. The optimization uses arithmetic means.*
- **约束**：权重 ≥ 0，权重之和 = 1（只做多、满仓、不加杠杆、不做空）。
  *Constraints: weights ≥ 0, weights sum to 1 (long-only, fully invested, no leverage, no shorting).*
- **波动率目标点**：在组合波动率 ≤ 目标值的条件下，最大化期望回报（scipy SLSQP）。
  *Volatility-target points: maximize expected return subject to portfolio volatility ≤ target (scipy SLSQP).*
- **最大夏普组合**：最大化（期望回报 − 无风险利率）÷ 波动率。
  *Maximum-Sharpe portfolio: maximize (expected return − risk-free rate) ÷ volatility.*
- **股债对比**：同一时期、同样方法，只用 ^SP500TR 与 AGG 两个资产。
  *Stock–bond comparison: same months, same method, using only ^SP500TR and AGG.*

---

## 四、主样本：各资产统计与相关性（2014-10 至 2026-11）
## Main Window: Asset Statistics and Correlations (2014-10 to 2026-11)

| Asset | Ticker | Ann. arithmetic mean | Ann. geometric return | Ann. volatility | Sharpe |
|---|---|---:|---:|---:|---:|
| S&P 500 TR | ^SP500TR | 13.68% | 13.35% | 14.76% | 0.79 |
| Nasdaq 100 (QQQ) | QQQ | 18.14% | 17.73% | 18.60% | 0.86 |
| Technology (XLK) | XLK | 20.55% | 20.14% | 20.53% | 0.90 |
| Health Care (XLV) | XLV | 11.36% | 10.82% | 14.49% | 0.64 |
| Financials (XLF) | XLF | 12.72% | 11.54% | 18.70% | 0.57 |
| Energy (XLE) | XLE | 10.61% | 6.61% | 29.01% | 0.29 |
| Consumer Staples (XLP) | XLP | 9.28% | 8.78% | 13.01% | 0.55 |
| Consumer Discretionary (XLY) | XLY | 13.53% | 12.34% | 19.35% | 0.59 |
| Industrials (XLI) | XLI | 12.82% | 11.79% | 18.00% | 0.60 |
| Utilities (XLU) | XLU | 10.35% | 9.57% | 15.34% | 0.54 |
| Materials (XLB) | XLB | 9.82% | 8.37% | 18.79% | 0.41 |
| Gold (GLD proxy) | GLD | 9.90% | 9.02% | 15.88% | 0.49 |
| Silver (SLV proxy) | SLV | 11.49% | 7.36% | 30.00% | 0.31 |
| Bitcoin (BTC-USD) | BTC-USD | 65.34% | 51.27% | 71.29% | 0.89 |
| Canada (XIC.TO, in USD) | XIC.TO | 9.20% | 8.06% | 16.82% | 0.42 |
| MSCI World (URTH) | URTH | 11.30% | 10.76% | 14.39% | 0.64 |
| US REIT (VNQ) | VNQ | 7.78% | 6.44% | 17.40% | 0.33 |
| 3M T-bill (TB3MS) | TBILL | 2.08% | 2.10% | 0.55% | 0.00 |
| US aggregate bond (AGG) | AGG | 1.89% | 1.79% | 4.91% | -0.04 |

月回报相关系数 / Correlation of monthly returns:

| | ^SP500TR | QQQ | XLK | XLV | XLF | XLE | XLP | XLY | XLI | XLU | XLB | GLD | SLV | BTC-USD | XIC.TO | URTH | VNQ | TBILL | AGG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ^SP500TR | 1.00 | 0.91 | 0.87 | 0.69 | 0.80 | 0.53 | 0.61 | 0.88 | 0.87 | 0.41 | 0.80 | 0.09 | 0.27 | 0.35 | 0.81 | 0.98 | 0.72 | 0.04 | 0.35 |
| QQQ | 0.91 | 1.00 | 0.97 | 0.52 | 0.57 | 0.29 | 0.41 | 0.84 | 0.70 | 0.26 | 0.61 | 0.07 | 0.24 | 0.34 | 0.63 | 0.88 | 0.56 | 0.03 | 0.35 |
| XLK | 0.87 | 0.97 | 1.00 | 0.44 | 0.51 | 0.27 | 0.36 | 0.74 | 0.65 | 0.23 | 0.54 | 0.05 | 0.22 | 0.32 | 0.59 | 0.84 | 0.49 | 0.03 | 0.32 |
| XLV | 0.69 | 0.52 | 0.44 | 1.00 | 0.60 | 0.41 | 0.66 | 0.54 | 0.64 | 0.41 | 0.69 | 0.13 | 0.23 | 0.13 | 0.56 | 0.69 | 0.62 | -0.03 | 0.33 |
| XLF | 0.80 | 0.57 | 0.51 | 0.60 | 1.00 | 0.64 | 0.53 | 0.69 | 0.83 | 0.31 | 0.76 | -0.10 | 0.10 | 0.30 | 0.78 | 0.81 | 0.62 | 0.02 | 0.16 |
| XLE | 0.53 | 0.29 | 0.27 | 0.41 | 0.64 | 1.00 | 0.38 | 0.40 | 0.57 | 0.20 | 0.62 | 0.01 | 0.16 | 0.17 | 0.70 | 0.56 | 0.40 | -0.00 | -0.01 |
| XLP | 0.61 | 0.41 | 0.36 | 0.66 | 0.53 | 0.38 | 1.00 | 0.50 | 0.65 | 0.64 | 0.65 | 0.21 | 0.22 | 0.15 | 0.55 | 0.62 | 0.69 | -0.03 | 0.37 |
| XLY | 0.88 | 0.84 | 0.74 | 0.54 | 0.69 | 0.40 | 0.50 | 1.00 | 0.75 | 0.33 | 0.71 | 0.03 | 0.17 | 0.35 | 0.71 | 0.85 | 0.67 | 0.00 | 0.36 |
| XLI | 0.87 | 0.70 | 0.65 | 0.64 | 0.83 | 0.57 | 0.65 | 0.75 | 1.00 | 0.46 | 0.85 | 0.07 | 0.21 | 0.27 | 0.81 | 0.88 | 0.70 | 0.03 | 0.27 |
| XLU | 0.41 | 0.26 | 0.23 | 0.41 | 0.31 | 0.20 | 0.64 | 0.33 | 0.46 | 1.00 | 0.43 | 0.29 | 0.25 | 0.17 | 0.40 | 0.41 | 0.66 | -0.01 | 0.46 |
| XLB | 0.80 | 0.61 | 0.54 | 0.69 | 0.76 | 0.62 | 0.65 | 0.71 | 0.85 | 0.43 | 1.00 | 0.23 | 0.32 | 0.27 | 0.83 | 0.83 | 0.66 | -0.02 | 0.31 |
| GLD | 0.09 | 0.07 | 0.05 | 0.13 | -0.10 | 0.01 | 0.21 | 0.03 | 0.07 | 0.29 | 0.23 | 1.00 | 0.78 | 0.08 | 0.24 | 0.13 | 0.16 | 0.12 | 0.39 |
| SLV | 0.27 | 0.24 | 0.22 | 0.23 | 0.10 | 0.16 | 0.22 | 0.17 | 0.21 | 0.25 | 0.32 | 0.78 | 1.00 | 0.11 | 0.38 | 0.31 | 0.23 | 0.06 | 0.30 |
| BTC-USD | 0.35 | 0.34 | 0.32 | 0.13 | 0.30 | 0.17 | 0.15 | 0.35 | 0.27 | 0.17 | 0.27 | 0.08 | 0.11 | 1.00 | 0.30 | 0.34 | 0.20 | -0.08 | 0.10 |
| XIC.TO | 0.81 | 0.63 | 0.59 | 0.56 | 0.78 | 0.70 | 0.55 | 0.71 | 0.81 | 0.40 | 0.83 | 0.24 | 0.38 | 0.30 | 1.00 | 0.86 | 0.67 | 0.06 | 0.36 |
| URTH | 0.98 | 0.88 | 0.84 | 0.69 | 0.81 | 0.56 | 0.62 | 0.85 | 0.88 | 0.41 | 0.83 | 0.13 | 0.31 | 0.34 | 0.86 | 1.00 | 0.72 | 0.06 | 0.39 |
| VNQ | 0.72 | 0.56 | 0.49 | 0.62 | 0.62 | 0.40 | 0.69 | 0.67 | 0.70 | 0.66 | 0.66 | 0.16 | 0.23 | 0.20 | 0.67 | 0.72 | 1.00 | -0.02 | 0.58 |
| TBILL | 0.04 | 0.03 | 0.03 | -0.03 | 0.02 | -0.00 | -0.03 | 0.00 | 0.03 | -0.01 | -0.02 | 0.12 | 0.06 | -0.08 | 0.06 | 0.06 | -0.02 | 1.00 | 0.08 |
| AGG | 0.35 | 0.35 | 0.32 | 0.33 | 0.16 | -0.01 | 0.37 | 0.36 | 0.27 | 0.46 | 0.31 | 0.39 | 0.30 | 0.10 | 0.36 | 0.39 | 0.58 | 0.08 | 1.00 |

- 黄金与股票的相关性很低（与 S&P 500 为 0.09），这是黄金进入多个前沿组合的主要原因。比特币与 S&P 500 的相关性为 0.35。
  *Gold has low correlation with equities (0.09 with the S&P 500), which is the main reason it enters several frontier portfolios. Bitcoin's correlation with the S&P 500 is 0.35.*
- 行业 ETF 与宽基指数高度重叠（QQQ 与 XLK 相关 0.97，S&P 500 与 URTH 相关 0.98）。高度相似的资产之间，优化器往往只保留样本内回报最高的一个，其余给 0。
  *Sector ETFs overlap heavily with broad indexes (QQQ–XLK 0.97, S&P 500–URTH 0.98). Among near-duplicates the optimizer tends to keep only the one with the highest in-sample return and set the others to 0.*

---

## 五、主样本：前沿上的关键点
## Main Window: Key Points on the Frontier

![历史有效前沿：左为主样本（含比特币），右为较长样本（不含比特币）。历史样本，不是预测。](assets/efficient-frontier/efficient_frontier_multi_asset.png)
*Historical efficient frontiers: left, main window with Bitcoin; right, longer window without Bitcoin. Historical sample, not a forecast.*

| 组合 / Portfolio | 年化期望回报 / Ann. E[r] | 年化波动率 / Ann. vol | 夏普 / Sharpe |
|---|---:|---:|---:|
| 最小方差 / Min variance | 2.14% | 0.54% | 0.109 |
| 波动率 ≤ 10% | 14.07% | 10.00% | 1.200 |
| 波动率 ≤ 15% | 20.08% | 15.00% | 1.200 |
| **波动率 ≤ 20%** | **25.40%** | **20.00%** | 1.166 |
| 波动率 ≤ 25% | 30.15% | 25.00% | 1.123 |
| 最大夏普 / Max Sharpe | 19.85% | 14.81% | 1.200 |

权重（%，0 表示权重为零或低于 0.05%）/ Weights (%, 0 means zero or below 0.05%):

| Asset | Min var | Vol 10% | Vol 15% | Vol 20% | Vol 25% | Max Sharpe |
|---|---:|---:|---:|---:|---:|---:|
| S&P 500 TR | 0 | 0 | 0 | 0 | 0 | 0 |
| Nasdaq 100 (QQQ) | 0 | 0 | 0 | 0 | 0 | 0 |
| Technology (XLK) | 0 | 22.4 | 33.8 | 46.2 | 57.2 | 33.3 |
| Health Care (XLV) | 0.1 | 13.1 | 19.0 | 11.3 | 0.9 | 19.3 |
| Financials (XLF) | 0 | 0 | 0 | 0 | 0 | 0 |
| Energy (XLE) | 0 | 0 | 0 | 0 | 0 | 0 |
| Consumer Staples (XLP) | 0.1 | 0 | 0 | 0 | 0 | 0 |
| Consumer Discretionary (XLY) | 0 | 0 | 0 | 0 | 0 | 0 |
| Industrials (XLI) | 0 | 0 | 0 | 0 | 0 | 0 |
| Utilities (XLU) | 0 | 6.3 | 8.9 | 1.0 | 0 | 9.2 |
| Materials (XLB) | 0 | 0 | 0 | 0 | 0 | 0 |
| Gold (GLD proxy) | 0 | 18.2 | 27.1 | 22.7 | 16.4 | 27.2 |
| Silver (SLV proxy) | 0 | 0 | 0 | 0 | 0 | 0 |
| Bitcoin (BTC-USD) | 0.1 | 7.4 | 11.3 | 18.8 | 25.5 | 11.0 |
| Canada (XIC.TO, in USD) | 0 | 0 | 0 | 0 | 0 | 0 |
| MSCI World (URTH) | 0 | 0 | 0 | 0 | 0 | 0 |
| US REIT (VNQ) | 0 | 0 | 0 | 0 | 0 | 0 |
| 3M T-bill (TB3MS) | 99.7 | 32.6 | 0 | 0 | 0 | 0 |
| 非零权重数 / Non-zero weights | 4 | 6 | 5 | 5 | 4 | 5 |

- **10% 波动率**：如果不含国库券，风险资产本身的最小方差波动率为 10.26%，10% 目标不可行。加入国库券后可行，10% 处有 32.6% 在国库券。
  *10% volatility: without T-bills, the minimum-variance volatility of the risky assets alone is 10.26%, so a 10% target is infeasible. With T-bills it is feasible, and 32.6% sits in T-bills at the 10% point.*
- **15% 到最大夏普之间**：在最大夏普组合（波动率 14.81%）以上，前沿不再持有国库券；15%、20%、25% 三点都是纯风险资产组合。
  *Above the maximum-Sharpe portfolio (volatility 14.81%) the frontier holds no T-bills; the 15%, 20% and 25% points are all risky-asset portfolios.*
- **25% 波动率**：比特币权重升到 25.5%，XLK 升到 57.2%。波动率目标越高，组合越集中在样本内回报最高的资产上。前沿的最高点是 100% 比特币。
  *25% volatility: Bitcoin rises to 25.5% and XLK to 57.2%. The higher the volatility target, the more the portfolio concentrates in the assets with the highest in-sample returns. The top of the frontier is 100% Bitcoin.*

---

## 六、与传统股债二维前沿的对比
## Comparison with the Traditional Stock–Bond Frontier

同一主样本内，股债组合：最小方差为 100% AGG（波动率 4.91%，回报 1.89%）；100% S&P 500 波动率 14.76%、回报 13.68%。主样本中 AGG 的算术平均（1.89%）低于平均国库券利率（2.08%），所以股债组合的最大夏普点就是 100% S&P 500。
*In the same main window, the stock–bond mix: minimum variance is 100% AGG (volatility 4.91%, return 1.89%); 100% S&P 500 has volatility 14.76% and return 13.68%. In the main window AGG's arithmetic mean (1.89%) is below the average T-bill rate (2.08%), so the maximum-Sharpe stock–bond mix is 100% S&P 500.*

**相同波动率下的期望回报 / Expected return at the same volatility**

| 波动率目标 / Vol target | 多资产 / Multi-asset E[r] | 股债 / Stock+bond E[r] | 差距 / Difference (pp) |
|---|---:|---:|---:|
| 10% | 14.07% | 9.24% | 4.83 |
| 15% | 20.08% | 13.68% | 6.40 |
| 20% | 25.40% | 13.68% | 11.72 |
| 25% | 30.15% | 13.68% | 16.47 |

- 股债组合的最高波动率是 14.76%（100% 股票）。15% 以上的目标，股债组合达不到，表中用它能达到的最高回报 13.68% 比较。
  *The stock–bond mix reaches at most 14.76% volatility (100% stocks). Above 15% it cannot reach the target, so the table compares against its highest attainable return, 13.68%.*
- 多资产宇宙在 10% 处的 14.07% 已经高于 S&P 500 的 13.68%，因此在这些点上，股债组合无法达到与多资产前沿相同的回报，「相同回报下波动率降低多少」无法计算。
  *At 10% the multi-asset universe already returns 14.07%, above the S&P 500's 13.68%, so at these points the stock–bond mix cannot reach the multi-asset return and the volatility reduction at equal return cannot be computed.*

**相同期望回报下的波动率 / Volatility at the same expected return**

| 年化期望回报 / Ann. E[r] | 多资产波动率 / Multi-asset vol | 股债波动率 / Stock+bond vol | 波动率降低 / Vol reduction (pp) |
|---|---:|---:|---:|
| 6.00% | 3.30% | 6.94% | 3.64 |
| 9.00% | 5.78% | 9.75% | 3.97 |
| 12.00% | 8.27% | 12.92% | 4.65 |
| 13.68%（= S&P 500） | 9.67% | 14.76% | 5.09 |

- 在股债组合能够达到的回报水平上，多资产前沿把所需波动率降低约 3.6–5.1 个百分点，即前沿向左上方移动。
  *At return levels the stock–bond mix can reach, the multi-asset frontier lowers the required volatility by about 3.6–5.1 percentage points: the frontier shifts up and to the left.*

---

## 七、稳健性检验
## Robustness Checks

### 1. 较长样本，不含比特币（2008-07 至 2026-11，221 个月）
### Longer Window, No Bitcoin (2008-07 to 2026-11, 221 months)

| Asset | Ann. arithmetic mean | Ann. geometric return | Ann. volatility | Sharpe |
|---|---:|---:|---:|---:|
| S&P 500 TR | 12.64% | 12.05% | 15.53% | 0.72 |
| Nasdaq 100 (QQQ) | 17.21% | 16.61% | 18.72% | 0.84 |
| Technology (XLK) | 17.70% | 17.00% | 19.61% | 0.83 |
| Health Care (XLV) | 12.54% | 12.12% | 14.48% | 0.77 |
| Financials (XLF) | 11.12% | 8.97% | 22.08% | 0.44 |
| Energy (XLE) | 8.68% | 5.09% | 27.16% | 0.27 |
| Consumer Staples (XLP) | 10.19% | 9.80% | 12.74% | 0.69 |
| Consumer Discretionary (XLY) | 14.83% | 13.70% | 19.71% | 0.68 |
| Industrials (XLI) | 12.49% | 11.12% | 19.44% | 0.57 |
| Utilities (XLU) | 8.76% | 7.89% | 15.05% | 0.49 |
| Materials (XLB) | 9.27% | 7.34% | 20.77% | 0.38 |
| Gold (GLD proxy) | 8.57% | 7.26% | 17.64% | 0.41 |
| Silver (SLV proxy) | 9.87% | 4.50% | 33.26% | 0.25 |
| Canada (XIC.TO, in USD) | 7.65% | 5.89% | 19.32% | 0.32 |
| US REIT (VNQ) | 9.28% | 6.97% | 22.12% | 0.36 |
| Global all-cap (VT) | 9.55% | 8.47% | 16.54% | 0.49 |
| 3M T-bill (TB3MS) | 1.42% | 1.43% | 0.52% | -0.00 |
| US aggregate bond (AGG) | 2.84% | 2.76% | 4.71% | 0.30 |

| 组合 / Portfolio | Ann. E[r] | Ann. vol | Sharpe |
|---|---:|---:|---:|
| 最小方差 / Min variance | 1.46% | 0.52% | 0.069 |
| 波动率 ≤ 10% | 11.14% | 10.00% | 0.971 |
| 波动率 ≤ 15% | 15.38% | 15.00% | 0.930 |
| 波动率 ≤ 20% | 17.70% | 19.61% | 0.830 |
| 波动率 ≤ 25% | 17.70% | 19.61% | 0.830 |
| 最大夏普 / Max Sharpe | 13.29% | 12.21% | 0.972 |

| Asset | Min var | Vol 10% | Vol 15% | Vol 20% | Vol 25% | Max Sharpe |
|---|---:|---:|---:|---:|---:|---:|
| S&P 500 TR | 0 | 0 | 0 | 0 | 0 | 0 |
| Nasdaq 100 (QQQ) | 0 | 0 | 8.1 | 0 | 0 | 0 |
| Technology (XLK) | 0 | 30.1 | 55.0 | 100.0 | 100.0 | 36.8 |
| Health Care (XLV) | 0.2 | 23.4 | 27.4 | 0 | 0 | 28.5 |
| Financials (XLF) | 0 | 0 | 0 | 0 | 0 | 0 |
| Energy (XLE) | 0 | 0 | 0 | 0 | 0 | 0 |
| Consumer Staples (XLP) | 0.2 | 11.7 | 0 | 0 | 0 | 14.2 |
| Consumer Discretionary (XLY) | 0 | 0 | 0 | 0 | 0 | 0 |
| Industrials (XLI) | 0 | 0 | 0 | 0 | 0 | 0 |
| Utilities (XLU) | 0 | 0 | 0 | 0 | 0 | 0 |
| Materials (XLB) | 0 | 0 | 0 | 0 | 0 | 0 |
| Gold (GLD proxy) | 0 | 16.8 | 9.5 | 0 | 0 | 20.5 |
| Silver (SLV proxy) | 0 | 0 | 0 | 0 | 0 | 0 |
| Canada (XIC.TO, in USD) | 0 | 0 | 0 | 0 | 0 | 0 |
| US REIT (VNQ) | 0 | 0 | 0 | 0 | 0 | 0 |
| Global all-cap (VT) | 0 | 0 | 0 | 0 | 0 | 0 |
| 3M T-bill (TB3MS) | 99.6 | 18.1 | 0 | 0 | 0 | 0 |
| 非零权重数 / Non-zero weights | 3 | 5 | 4 | 1 | 1 | 4 |

- 不含比特币时，风险资产的最小方差波动率为 10.72%；10% 目标靠 18.1% 国库券实现。
  *Without Bitcoin, the risky-asset minimum-variance volatility is 10.72%; the 10% target is met with 18.1% in T-bills.*
- 不含比特币时，XLK 是样本内回报最高的风险资产（17.70%，波动率 19.61%）。所以 20% 和 25% 目标下的最优组合都是 100% XLK，25% 目标的约束不起作用。
  *Without Bitcoin, XLK is the risky asset with the highest in-sample return (17.70%, volatility 19.61%). So at the 20% and 25% targets the optimum is 100% XLK, and the 25% constraint does not bind.*

| 波动率目标 / Vol target | 多资产 / Multi-asset E[r] | 股债 / Stock+bond E[r] | 差距 (pp) |
|---|---:|---:|---:|
| 10% | 11.14% | 8.73% | 2.41 |
| 15% | 15.38% | 12.28% | 3.10 |
| 20% | 17.70% | 12.64% | 5.06 |
| 25% | 17.70% | 12.64% | 5.06 |

| 年化期望回报 / Ann. E[r] | 多资产波动率 | 股债波动率 | 波动率降低 (pp) |
|---|---:|---:|---:|
| 6.00% | 4.73% | 6.62% | 1.89 |
| 9.00% | 7.80% | 10.37% | 2.56 |
| 12.00% | 10.88% | 14.60% | 3.72 |
| 12.64%（= S&P 500） | 11.54% | 15.53% | 3.99 |

- 较长样本中，10% 处多资产回报 11.14%，股债组合要达到同样回报需要 13.36% 的波动率，多 3.36 个百分点。
  *In the longer window, the multi-asset return at 10% is 11.14%; the stock–bond mix needs 13.36% volatility for the same return, 3.36 percentage points more.*
- 较长样本的股债对比：100% S&P 500 回报 12.64%、波动率 15.53%；股债最大夏普组合为 64.6% S&P 500 + 35.4% AGG（回报 9.17%，波动率 10.60%，夏普 0.731）。
  *Stock–bond comparison in the longer window: 100% S&P 500 returns 12.64% with 15.53% volatility; the maximum-Sharpe stock–bond mix is 64.6% S&P 500 + 35.4% AGG (return 9.17%, volatility 10.60%, Sharpe 0.731).*

### 2. 主样本去掉比特币（同一时期）
### Main Window with Bitcoin Removed (same months)

| 组合 / Portfolio | Ann. E[r] | Ann. vol | Sharpe |
|---|---:|---:|---:|
| 波动率 ≤ 10% | 12.51% | 10.00% | 1.043 |
| 波动率 ≤ 15% | 17.13% | 15.00% | 1.004 |
| 波动率 ≤ 20% | 20.26% | 20.00% | 0.909 |
| 波动率 ≤ 25% | 20.55% | 20.53% | 0.900 |
| 最大夏普 / Max Sharpe | 14.65% | 12.04% | 1.044 |

| Asset | Vol 10% | Vol 15% | Vol 20% | Vol 25% | Max Sharpe |
|---|---:|---:|---:|---:|---:|
| Technology (XLK) | 33.8 | 67.3 | 97.3 | 100.0 | 40.9 |
| Health Care (XLV) | 9.5 | 1.8 | 0 | 0 | 11.2 |
| Financials (XLF) | 5.1 | 0 | 0 | 0 | 6.2 |
| Utilities (XLU) | 10.7 | 8.0 | 0 | 0 | 12.8 |
| Gold (GLD proxy) | 24.0 | 22.9 | 2.7 | 0 | 28.9 |
| 3M T-bill (TB3MS) | 16.9 | 0 | 0 | 0 | 0 |
| 非零权重数 / Non-zero weights | 6 | 4 | 2 | 1 | 5 |

*表中省略了所有组合中权重都为 0 的资产。/ Assets with zero weight in every portfolio are omitted.*

| 波动率目标 | 多资产（无比特币）E[r] | 股债 E[r] | 差距 (pp) |
|---|---:|---:|---:|
| 10% | 12.51% | 9.24% | 3.27 |
| 15% | 17.13% | 13.68% | 3.45 |
| 20% | 20.26% | 13.68% | 6.58 |
| 25% | 20.55% | 13.68% | 6.87 |

### 3. 单一资产权重上限 20%（仅作示意）
### 20% Weight Cap per Asset (illustration only)

上限 20% 只是示意，不是建议的约束；是否设上限、设多少：**TBD**。上限同样适用于国库券。
*The 20% cap is an illustration, not a recommended constraint; whether to cap weights, and at what level: **TBD**. The cap also applies to T-bills.*

| 组合 / Portfolio | 主样本 E[r] / Main E[r] | 主样本波动率 | 较长样本 E[r] / Longer E[r] | 较长样本波动率 |
|---|---:|---:|---:|---:|
| 波动率 ≤ 10% | 13.78% | 10.00% | 11.11% | 10.00% |
| 波动率 ≤ 15% | 19.85% | 15.00% | 14.65% | 15.00% |
| 波动率 ≤ 20% | 25.06% | 20.00% | 14.99% | 16.04% |
| 波动率 ≤ 25% | 26.25% | 23.17% | 14.99% | 16.04% |
| 最大夏普 / Max Sharpe | 16.01% | 11.66% | 10.84% | 9.72% |

主样本、上限 20% 时的权重（%）/ Main window weights with the 20% cap (%):

| Asset | Vol 10% | Vol 15% | Vol 20% | Vol 25% | Max Sharpe |
|---|---:|---:|---:|---:|---:|
| S&P 500 TR | 0 | 0 | 0 | 20.0 | 0 |
| Nasdaq 100 (QQQ) | 0 | 11.8 | 20.0 | 20.0 | 2.9 |
| Technology (XLK) | 20.0 | 20.0 | 20.0 | 20.0 | 20.0 |
| Health Care (XLV) | 18.1 | 20.0 | 19.7 | 0 | 18.8 |
| Financials (XLF) | 0.8 | 0 | 0 | 0 | 0 |
| Consumer Staples (XLP) | 4.5 | 0 | 0 | 0 | 0 |
| Consumer Discretionary (XLY) | 0 | 0 | 0 | 20.0 | 0 |
| Utilities (XLU) | 11.2 | 13.3 | 0.3 | 0 | 9.3 |
| Gold (GLD proxy) | 20.0 | 20.0 | 20.0 | 0 | 20.0 |
| Bitcoin (BTC-USD) | 5.4 | 12.1 | 20.0 | 20.0 | 9.0 |
| 3M T-bill (TB3MS) | 20.0 | 2.9 | 0 | 0 | 20.0 |
| 非零权重数 / Non-zero weights | 8 | 7 | 6 | 5 | 7 |

*省略了所有组合中权重都为 0 的资产。/ Assets with zero weight in every portfolio are omitted.*

### 稳健性小结
### Robustness Summary

- **比特币影响很大**：主样本 20% 处，含比特币 25.40%，去掉后 20.26%，相差 5.14 个百分点。比特币只有约 12 年历史，而且这段历史恰好是它从很小的市场成长起来的时期。
  *Bitcoin matters a lot: at 20% in the main window, 25.40% with Bitcoin versus 20.26% without, a gap of 5.14 percentage points. Bitcoin has only about 12 years of history, and that history is the period in which it grew from a tiny market.*
- **样本期影响很大**：不含比特币时，20% 处主样本时期为 20.26%，较长样本为 17.70%（100% XLK）。
  *The sample period matters a lot: without Bitcoin, 20.26% at 20% volatility in the main-window period versus 17.70% in the longer window (100% XLK).*
- **上限让组合分散一些，但回报下降**：主样本 20% 处加 20% 上限后为 25.06%，变化不大；较长样本 20% 处从 17.70% 降到 14.99%，因为 100% XLK 被拆开。上限也让最大夏普组合持有 20% 国库券。
  *A cap spreads the portfolio but lowers returns: at 20% in the main window the 20% cap gives 25.06%, little change; in the longer window it falls from 17.70% to 14.99%, because 100% XLK is broken up. The cap also puts 20% in T-bills in the maximum-Sharpe portfolio.*
- **共同点**：无论哪种设定，前沿组合都集中在科技（XLK）、黄金和比特币，宽基股票指数权重几乎总是 0。
  *Common pattern: in every setting the frontier portfolios concentrate in technology (XLK), gold and Bitcoin, and broad equity indexes almost always get 0.*

---

## 八、相关性并不稳定
## Correlations Are Not Stable

把样本对半分开，比较相关系数 / Split each sample in half and compare correlations:

主样本 / Main window（2014-10 至 2020-10 对 2020-11 至 2026-11）：

| Pair | Full sample | First half | Second half |
|---|---:|---:|---:|
| ^SP500TR / AGG | 0.35 | -0.06 | 0.58 |
| ^SP500TR / GLD | 0.09 | 0.02 | 0.14 |
| ^SP500TR / QQQ | 0.91 | 0.92 | 0.91 |
| GLD / SLV | 0.78 | 0.74 | 0.80 |
| ^SP500TR / VNQ | 0.72 | 0.63 | 0.79 |
| XIC.TO / ^SP500TR | 0.81 | 0.82 | 0.82 |
| ^SP500TR / BTC-USD | 0.35 | 0.22 | 0.52 |
| GLD / BTC-USD | 0.08 | 0.09 | 0.09 |

较长样本 / Longer window（2008-07 至 2017-08 对 2017-09 至 2026-11）：

| Pair | Full sample | First half | Second half |
|---|---:|---:|---:|
| ^SP500TR / AGG | 0.27 | 0.09 | 0.40 |
| ^SP500TR / GLD | 0.12 | 0.08 | 0.16 |
| ^SP500TR / QQQ | 0.91 | 0.91 | 0.92 |
| GLD / SLV | 0.80 | 0.81 | 0.77 |
| ^SP500TR / VNQ | 0.74 | 0.75 | 0.77 |
| XIC.TO / ^SP500TR | 0.83 | 0.83 | 0.85 |

- **警告**：相关性会随时间变化。股票与综合债券的相关性在主样本前半段为 −0.06，后半段为 0.58；股票与比特币从 0.22 升到 0.52。用全样本平均相关性算出的前沿，不代表未来的相关性结构。
  *Warning: correlations change over time. Stock–aggregate bond correlation was −0.06 in the first half of the main window and 0.58 in the second; stock–Bitcoin rose from 0.22 to 0.52. A frontier computed from full-sample average correlations does not represent the future correlation structure.*

---

## 九、诚实性说明与局限
## Honesty Notes and Limitations

- **历史样本，不是预测**：期望收益、波动率、相关性全部来自过去的样本，不能当作未来的预期。
  *Historical sample, not a forecast: expected returns, volatilities and correlations all come from past samples and are not expectations for the future.*
- **估计误差与「误差最大化」**：均值-方差优化对期望收益的估计误差非常敏感，被称为「误差最大化器」（error maximizer）。它倾向于给出角点解，把大量权重放在样本内表现最好的资产上，例如本文中的比特币、XLK、QQQ。
  *Estimation error and the "error maximizer": mean-variance optimization is very sensitive to errors in expected-return estimates and is called an "error maximizer". It tends to produce corner solutions that put large weights on the best past performers, such as Bitcoin, XLK and QQQ here.*
- **比特币的短历史主导结果**：比特币的算术平均回报（65.34%）远高于其他资产，使主样本前沿的高波动部分向比特币倾斜。
  *Bitcoin's short history dominates: its arithmetic mean return (65.34%) is far above the other assets, tilting the high-volatility part of the main-window frontier toward Bitcoin.*
- **幸存者偏差、前视偏差与样本期选择**：行业 ETF、GLD、SLV 等是存活下来的产品；选择哪些资产、从哪个月开始，都会影响结果。本文的宇宙和样本期是按数据可得性确定的，本身就是一种选择。
  *Survivorship, look-ahead and period-selection bias: sector ETFs, GLD, SLV and others are products that survived; which assets are chosen and which month the sample starts both affect results. The universe and windows here were set by data availability, which is itself a choice.*
- **未计税费、交易成本和汇率**：所有回报为美元回报，未扣税和交易费用。对加拿大投资者，汇率变动会改变以加元计算的回报和波动率；汇率影响：**TBD**（参见 [汇率风险](currency-risk.md)）。
  *No taxes, trading costs or currency effects: all returns are in USD, before taxes and trading costs. For a Canadian investor, exchange-rate moves change returns and volatility measured in CAD; the FX effect: **TBD** (see [Currency Risk](currency-risk.md)).*
- **代理误差**：GLD、SLV 是 ETF，扣除费用，并不完全等于现货价格；国库券月回报用 TB3MS ÷ 12 近似。
  *Proxy error: GLD and SLV are ETFs, net of fees, and not exactly equal to spot prices; the T-bill monthly return is approximated as TB3MS ÷ 12.*
- **再平衡假设**：均值-方差框架隐含按固定权重计算的月度回报，相当于每月再平衡，未计再平衡成本。
  *Rebalancing assumption: the mean-variance framework implicitly uses monthly returns at fixed weights, equivalent to monthly rebalancing, with no rebalancing costs.*
- **不改变目标配置**：本文不改变 Jenny 的目标配置。本仓库禁止技术分析与择时；本文只是对历史敞口（比例）的描述，任何配置讨论仍以三件事为准：实际配置偏离目标多少、现金储备是否充足、风险资产能否跑赢通胀。若要把前沿用于年度回顾中的「有效前沿检查」，见 [年度回顾](annual-review.md)。
  *No change to the target allocation: this note does not change Jenny's target allocation. The repository bans technical analysis and timing; this note only describes historical exposure (weights), and any allocation discussion still rests on three things: how far the actual allocation drifts from target, whether the cash reserve is sufficient, and whether risk assets beat inflation. For using a frontier in the annual "efficient-frontier check", see [Annual Review](annual-review.md).*
- **改进估计的思路**：Black-Litterman 模型把市场均衡回报与主观观点结合，用来缓解期望收益估计不稳定的问题，见 [Black-Litterman 模型](black-litterman.md)。
  *A way to improve estimates: the Black-Litterman model combines market-equilibrium returns with views to ease the instability of expected-return estimates; see [Black-Litterman](black-litterman.md).*

---

## 十、待定参数（TBD）
## Open Parameters (TBD)

1. 数据源选择：各资产用哪个指数或 ETF（例如黄金、白银用 GLD/SLV 还是 GC=F/SI=F；全球用 URTH 还是 VT）。/ Data source choice: which index or ETF for each asset (GLD/SLV vs GC=F/SI=F for gold and silver; URTH vs VT for global).
2. 样本期：主样本与较长样本的起止是否合适，是否加入更多样本期。/ Sample windows: whether the main and longer windows are appropriate, and whether to add more windows.
3. 数据频率：月度还是年度（或其他）。/ Data frequency: monthly or annual (or other).
4. 期望收益的取法：历史算术平均、几何回报，还是其他估计。/ Expected-return choice: historical arithmetic mean, geometric return, or another estimate.
5. 无风险利率：TB3MS 月平均，还是其他 3 个月以内的短期国债序列。/ Risk-free rate: TB3MS monthly average, or another T-bill series of 3 months or less.
6. 是否允许国库券进入多资产宇宙（本文允许，用于让 10% 波动率目标可行）。/ Whether T-bills may enter the multi-asset universe (allowed here so that the 10% volatility target is feasible).
7. 是否设置单一资产权重上限，以及上限水平（本文 20% 仅为示意）。/ Whether to cap single-asset weights, and at what level (20% here is illustrative).
8. 是否纳入比特币。/ Whether to include Bitcoin.
9. 汇率：以美元还是加元计算回报。/ Currency: returns in USD or CAD.
10. 股债对比中的债券代理：AGG 还是其他综合债券指数。/ Bond proxy in the comparison: AGG or another aggregate bond index.
11. 波动率目标是否只看 10%、15%、20%、25%。/ Whether 10%, 15%, 20% and 25% are the only volatility targets of interest.

---

## 十一、可复现代码
## Reproducible Code

脚本也单独保存在 [`efficient_frontier_multi_asset.py`](efficient_frontier_multi_asset.py)。运行 `python3 efficient_frontier_multi_asset.py` 会重新下载数据并输出本文的表格；依赖 numpy、pandas、scipy、matplotlib、yfinance、requests。
*The script is also saved separately as [`efficient_frontier_multi_asset.py`](efficient_frontier_multi_asset.py). Running `python3 efficient_frontier_multi_asset.py` downloads fresh data and prints the tables in this note; it needs numpy, pandas, scipy, matplotlib, yfinance and requests.*

```python
#!/usr/bin/env python3
"""
Multi-asset mean-variance efficient frontier (academic Markowitz concept)
多资产均值-方差有效前沿（Markowitz 学术概念）

Purpose / 用途
--------------
Estimate, from HISTORICAL monthly total returns, the long-only, fully invested
efficient frontier of a multi-asset universe, report the frontier portfolios at
annualized volatility targets of 10%, 15%, 20% and 25% and the maximum-Sharpe
portfolio, and compare the frontier with the traditional two-asset
stock + aggregate-bond frontier over the same months.
用历史月度总回报估算只做多、满仓的多资产有效前沿，给出年化波动率 10%/15%/20%/25%
处的前沿组合与最大夏普组合，并与同期传统「股票 + 综合债券」两资产前沿比较。

Historical sample only; NOT a forecast and NOT a target allocation.
仅为历史样本，不是预测，也不是目标配置。本仓库禁止技术分析与择时；本脚本只做敞口（比例）分析。

Data / 数据
-----------
- Yahoo Finance via yfinance, auto_adjust=True (adjusted close = total return proxy
  for ETFs; ^SP500TR is the S&P 500 Total Return index).
- FRED TB3MS: 3-month Treasury bill, secondary market rate, monthly average,
  percent per year (risk-free rate; 3 months or shorter only).
Data are downloaded on every run unless --cache DIR is given (DIR holds
prices_daily.csv and tb3ms.csv). Downloaded data are not committed.

Method / 方法
-------------
- Month-end prices = last available close in each calendar month; the current,
  unfinished month is dropped. Monthly return = month-end / previous month-end - 1.
- Expected return: arithmetic mean of monthly returns x 12.
- Volatility: sample standard deviation (ddof=1) of monthly returns x sqrt(12).
- Covariance: sample covariance of monthly returns x 12.
- Optimization: scipy SLSQP, weights >= 0, sum of weights = 1 (no leverage, no shorting).
  * Frontier point at volatility target s: maximize w'mu  s.t. sqrt(w'Sigma w) <= s.
  * Minimum-variance portfolio: minimize w'Sigma w.
  * Maximum-Sharpe portfolio: maximize (w'mu - rf) / sqrt(w'Sigma w).

Usage / 用法
------------
    python3 efficient_frontier_multi_asset.py                 # download fresh data
    python3 efficient_frontier_multi_asset.py --cache /tmp/ef # reuse cached CSVs
    python3 efficient_frontier_multi_asset.py --no-chart      # skip the PNG
Outputs are printed as Markdown tables; the chart is written to
assets/efficient-frontier/efficient_frontier_multi_asset.png next to this script.
"""

from __future__ import annotations

import argparse
import io
import os
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
CHART_PATH = os.path.join(HERE, "assets", "efficient-frontier", "efficient_frontier_multi_asset.png")
FRED_TB3MS = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=TB3MS"

# ---------------------------------------------------------------------------
# Universe (data source choice: TBD, Jenny to confirm)
# ---------------------------------------------------------------------------
NAMES = {
    "^SP500TR": "S&P 500 TR",
    "QQQ": "Nasdaq 100 (QQQ)",
    "XLK": "Technology (XLK)",
    "XLV": "Health Care (XLV)",
    "XLF": "Financials (XLF)",
    "XLE": "Energy (XLE)",
    "XLP": "Consumer Staples (XLP)",
    "XLY": "Consumer Discretionary (XLY)",
    "XLI": "Industrials (XLI)",
    "XLU": "Utilities (XLU)",
    "XLB": "Materials (XLB)",
    "GLD": "Gold (GLD proxy)",
    "SLV": "Silver (SLV proxy)",
    "BTC-USD": "Bitcoin (BTC-USD)",
    "XIC.TO": "Canada (XIC.TO, in USD)",
    "URTH": "MSCI World (URTH)",
    "VT": "Global all-cap (VT)",
    "VNQ": "US REIT (VNQ)",
    "AGG": "US aggregate bond (AGG)",
    "TBILL": "3M T-bill (TB3MS)",
}
MAIN_ASSETS = ["^SP500TR", "QQQ", "XLK", "XLV", "XLF", "XLE", "XLP", "XLY", "XLI", "XLU", "XLB",
               "GLD", "SLV", "BTC-USD", "XIC.TO", "URTH", "VNQ"]
LONG_ASSETS = [a for a in MAIN_ASSETS if a not in ("BTC-USD", "URTH")] + ["VT"]
TBILL = "TBILL"                    # 3-month T-bill, the only risk-free asset in the universe
BENCH = ["^SP500TR", "AGG"]          # traditional stock + bond comparison only
ALL_TICKERS = sorted(set(MAIN_ASSETS + LONG_ASSETS + BENCH + ["CADUSD=X"]))
VOL_TARGETS = [0.10, 0.15, 0.20, 0.25]
WEIGHT_CAP = 0.20                    # illustration only
ZERO_TOL = 5e-4                      # weights below 0.05% are shown as 0


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------
def load_data(cache: str | None):
    if cache:
        prices = pd.read_csv(os.path.join(cache, "prices_daily.csv"), index_col=0, parse_dates=True)
        tb = pd.read_csv(os.path.join(cache, "tb3ms.csv"), index_col=0, parse_dates=True).iloc[:, 0]
    else:
        import requests
        import yfinance as yf
        prices = yf.download(ALL_TICKERS, start="1990-01-01", auto_adjust=True, progress=False)["Close"]
        txt = requests.get(FRED_TB3MS, timeout=30).text
        tb = pd.read_csv(io.StringIO(txt), index_col=0, parse_dates=True).iloc[:, 0]
    tb = pd.to_numeric(tb, errors="coerce").dropna()
    prices = to_usd(prices)
    return prices, tb


def to_usd(prices: pd.DataFrame) -> pd.DataFrame:
    """XIC.TO trades in CAD; convert its price to USD with CADUSD=X so every series is in USD."""
    prices = prices.copy()
    fx = prices["CADUSD=X"].reindex(prices.index).ffill(limit=4)
    prices["XIC.TO"] = prices["XIC.TO"] * fx
    return prices


def monthly_returns(prices: pd.DataFrame, asof: pd.Timestamp | None = None) -> pd.DataFrame:
    """Month-end to month-end simple returns; drop the unfinished current month."""
    asof = pd.Timestamp.today().normalize() if asof is None else asof
    px = prices.sort_index()
    # forward-fill within gaps of at most 4 days so a holiday month-end still uses the last close
    px = px.ffill(limit=4)
    me = px.resample("ME").last()
    last_complete = (asof.replace(day=1) - pd.Timedelta(days=1))
    me = me[me.index <= last_complete]
    return me.pct_change(fill_method=None)


def add_tbill(r: pd.DataFrame, tb: pd.Series) -> pd.DataFrame:
    """Append the T-bill monthly return: that month's TB3MS (percent per year) / 100 / 12."""
    t = tb.copy()
    t.index = t.index.to_period("M")
    key = r.index.to_period("M")
    vals = t.reindex(key)
    if vals.isna().any():
        raise SystemExit("TB3MS missing for some months")
    out = r.copy()
    out[TBILL] = vals.values / 100.0 / 12.0
    return out


def common_window(rets: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    sub = rets[cols].dropna(how="any")
    # keep only the contiguous block ending at the last common month
    return sub


def rf_annual(tb: pd.Series, months: pd.DatetimeIndex) -> float:
    """Average TB3MS (percent per year) over the sample months, as a decimal."""
    key = months.to_period("M")
    t = tb.copy()
    t.index = t.index.to_period("M")
    vals = t.reindex(key)
    if vals.isna().any():
        missing = [str(p) for p in vals[vals.isna()].index]
        raise SystemExit(f"TB3MS missing for months: {missing}")
    return float(vals.mean()) / 100.0


# ---------------------------------------------------------------------------
# Statistics
# ---------------------------------------------------------------------------
def stats(r: pd.DataFrame):
    mu = r.mean().values * 12.0
    cov = r.cov().values * 12.0
    vol = np.sqrt(np.diag(cov))
    geo = (1.0 + r).prod().values ** (12.0 / len(r)) - 1.0
    return mu, cov, vol, geo


def port_ret(w, mu):
    return float(w @ mu)


def port_vol(w, cov):
    return float(np.sqrt(max(w @ cov @ w, 0.0)))


# ---------------------------------------------------------------------------
# Optimization (long-only, fully invested)
# ---------------------------------------------------------------------------
def _starts(n, cap):
    s = [np.ones(n) / n]
    for i in range(n):
        e = np.zeros(n)
        e[i] = 1.0
        if cap is None or cap >= 1.0:
            s.append(e)
        else:  # feasible single-asset-heavy start under a cap
            e[:] = min(cap, 1.0)
            rest = 1.0 - e[i]
            if n > 1:
                e += 0.0
                others = [j for j in range(n) if j != i]
                for j in others:
                    e[j] = rest / len(others)
            s.append(e)
    return s


def _bounds(n, cap):
    hi = 1.0 if cap is None else cap
    return [(0.0, hi)] * n


def _solve(obj, n, cap, extra_cons, jac=None):
    cons = [{"type": "eq", "fun": lambda w: w.sum() - 1.0}] + extra_cons
    best = None
    for w0 in _starts(n, cap):
        res = minimize(obj, w0, jac=jac, method="SLSQP", bounds=_bounds(n, cap), constraints=cons,
                       options={"maxiter": 1000, "ftol": 1e-12})
        w = np.clip(res.x, 0.0, None)
        w = w / w.sum()
        if abs(w.sum() - 1) > 1e-8:
            continue
        if cap is not None and w.max() > cap + 1e-6:
            continue
        if any(c["fun"](w) < -1e-7 for c in extra_cons):
            continue
        val = obj(w)
        if best is None or val < best[0] - 1e-14:
            best = (val, w)
    if best is None:
        raise RuntimeError("optimizer failed")
    w = best[1].copy()
    w[w < 1e-6] = 0.0
    w = w / w.sum()
    return w


def min_variance(mu, cov, cap=None):
    n = len(mu)
    return _solve(lambda w: w @ cov @ w, n, cap, [], jac=lambda w: 2 * cov @ w)


def max_return_at_vol(mu, cov, target, cap=None):
    """Max expected return s.t. vol <= target. Returns None if infeasible."""
    n = len(mu)
    wmv = min_variance(mu, cov, cap)
    if port_vol(wmv, cov) > target + 1e-9:
        return None
    cons = [{"type": "ineq", "fun": lambda w, t=target: t * t - w @ cov @ w}]
    return _solve(lambda w: -(w @ mu), n, cap, cons, jac=lambda w: -mu)


def max_sharpe(mu, cov, rf, cap=None):
    n = len(mu)

    def neg_sharpe(w):
        v = port_vol(w, cov)
        return -(w @ mu - rf) / v if v > 0 else 0.0
    return _solve(neg_sharpe, n, cap, [])


def frontier_curve(mu, cov, cap=None, points=60):
    """Efficient frontier: min variance for return targets from the min-variance
    portfolio's return up to the maximum achievable expected return."""
    n = len(mu)
    wmv = min_variance(mu, cov, cap)
    r_lo = port_ret(wmv, mu)
    # maximum achievable expected return (long-only): largest mu, or capped mix
    if cap is None:
        r_hi = float(mu.max())
    else:
        order = np.argsort(-mu)
        w = np.zeros(n)
        left = 1.0
        for i in order:
            take = min(cap, left)
            w[i] = take
            left -= take
            if left <= 1e-12:
                break
        r_hi = port_ret(w, mu)
    out = []
    for tgt in np.linspace(r_lo, r_hi, points):
        cons = [{"type": "ineq", "fun": lambda w, t=tgt: w @ mu - t}]
        w = _solve(lambda w: w @ cov @ w, n, cap, cons, jac=lambda w: 2 * cov @ w)
        out.append((port_vol(w, cov), port_ret(w, mu)))
    return np.array(out)


def min_vol_at_return(mu, cov, target_ret, cap=None):
    """Lowest volatility among portfolios with expected return >= target_ret (None if impossible)."""
    n = len(mu)
    if target_ret > float(mu.max()) + 1e-9 and cap is None:
        return None
    target_ret = min(target_ret, float(mu.max())) if cap is None else target_ret
    cons = [{"type": "ineq", "fun": lambda w, t=target_ret: w @ mu - t}]
    try:
        w = _solve(lambda w: w @ cov @ w, n, cap, cons, jac=lambda w: 2 * cov @ w)
    except RuntimeError:
        return None
    if port_ret(w, mu) < target_ret - 1e-5:
        return None
    return w


# ---------------------------------------------------------------------------
# Reporting helpers
# ---------------------------------------------------------------------------
def pct(x, d=2):
    return "n/a" if x is None else f"{x * 100:.{d}f}%"


def wstr(x):
    return "0" if x < ZERO_TOL else f"{x * 100:.1f}"


def period_label(r: pd.DataFrame) -> str:
    return f"{r.index.min():%Y-%m} to {r.index.max():%Y-%m} ({len(r)} monthly returns)"


def asset_table(r, rf):
    mu, cov, vol, geo = stats(r)
    lines = ["| Asset | Ticker | Ann. arithmetic mean | Ann. geometric return | Ann. volatility | Sharpe |",
             "|---|---|---:|---:|---:|---:|"]
    for i, c in enumerate(r.columns):
        lines.append(f"| {NAMES.get(c, c)} | {c} | {pct(mu[i])} | {pct(geo[i])} | {pct(vol[i])} | {(mu[i]-rf)/vol[i]:.2f} |")
    return "\n".join(lines)


def corr_table(r):
    c = r.corr()
    cols = list(r.columns)
    lines = ["| | " + " | ".join(cols) + " |", "|---|" + "---:|" * len(cols)]
    for a in cols:
        lines.append(f"| {a} | " + " | ".join(f"{c.loc[a, b]:.2f}" for b in cols) + " |")
    return "\n".join(lines)


def weights_table(cols, rows):
    """rows: list of (label, weights or None)."""
    lines = ["| Asset | " + " | ".join(lbl for lbl, _ in rows) + " |",
             "|---|" + "---:|" * len(rows)]
    for i, c in enumerate(cols):
        cells = []
        for _, w in rows:
            cells.append("—" if w is None else wstr(w[i]))
        lines.append(f"| {NAMES.get(c, c)} | " + " | ".join(cells) + " |")
    nz = ["—" if w is None else str(int((w >= ZERO_TOL).sum())) for _, w in rows]
    lines.append("| Non-zero weights / 非零权重数 | " + " | ".join(nz) + " |")
    return "\n".join(lines)


def describe(w, mu, cov, rf):
    if w is None:
        return None
    r_, v_ = port_ret(w, mu), port_vol(w, cov)
    return {"ret": r_, "vol": v_, "sharpe": (r_ - rf) / v_}


# ---------------------------------------------------------------------------
# Analysis blocks
# ---------------------------------------------------------------------------
def run_universe(r: pd.DataFrame, rf: float, cap=None, targets=VOL_TARGETS):
    mu, cov, _, _ = stats(r)
    res = {"mu": mu, "cov": cov, "minvar": min_variance(mu, cov, cap), "points": {}}
    for t in targets:
        res["points"][t] = max_return_at_vol(mu, cov, t, cap)
    res["maxsharpe"] = max_sharpe(mu, cov, rf, cap)
    res["maxret_w"] = None
    return res


def two_asset_point_at_vol(r2: pd.DataFrame, target: float):
    mu, cov, _, _ = stats(r2)
    return max_return_at_vol(mu, cov, target), mu, cov


def compare_block(rmulti: pd.DataFrame, r2: pd.DataFrame, rf: float, label: str):
    mu_m, cov_m, _, _ = stats(rmulti)
    mu_b, cov_b, _, _ = stats(r2)
    lines = [f"**{label}**", "",
             "| Vol target | Multi-asset E[r] | Stock+bond E[r] | Difference (pp) | Stock+bond vol at the multi-asset E[r] | Vol difference (pp) |",
             "|---|---:|---:|---:|---:|---:|"]
    out = {}
    for t in VOL_TARGETS:
        wm = max_return_at_vol(mu_m, cov_m, t)
        wb = max_return_at_vol(mu_b, cov_b, t)
        if wm is None:
            lines.append(f"| {pct(t,0)} | infeasible | | | | |")
            continue
        rm_ = port_ret(wm, mu_m)
        if wb is None:
            lines.append(f"| {pct(t,0)} | {pct(rm_)} | infeasible (below min-variance vol) | | | |")
            continue
        rb_ = port_ret(wb, mu_b)
        # stock+bond portfolio on its efficient side with expected return = rm_
        wsame = min_vol_at_return(mu_b, cov_b, rm_)
        if wsame is None:
            same_txt, red_txt = "not reachable", "—"
            vs = None
        else:
            vs = port_vol(wsame, cov_b)
            same_txt, red_txt = pct(vs), f"{(vs - t) * 100:.2f}"
        lines.append(f"| {pct(t,0)} | {pct(rm_)} | {pct(rb_)} | {(rm_ - rb_) * 100:.2f} | {same_txt} | {red_txt} |")
        out[t] = (rm_, rb_, vs)
    return "\n".join(lines), out


def split_corr_check(r: pd.DataFrame, pairs):
    h = len(r) // 2
    a, b = r.iloc[:h], r.iloc[h:]
    lines = ["| Pair | Full sample | First half | Second half |", "|---|---:|---:|---:|"]
    for x, y in pairs:
        lines.append(f"| {x} / {y} | {r[x].corr(r[y]):.2f} | {a[x].corr(a[y]):.2f} | {b[x].corr(b[y]):.2f} |")
    return "\n".join(lines), (a.index.min(), a.index.max(), b.index.min(), b.index.max())


def make_chart(main, long_, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(14, 6.2))
    panels = [
        (axes[0], main, "Main window incl. Bitcoin"),
        (axes[1], long_, "Longer window excl. Bitcoin (VT as global proxy)"),
    ]
    for ax, d, title in panels:
        r = d["rets"]
        mu, cov, vol, _ = stats(r)
        ax.scatter(vol * 100, mu * 100, s=28, color="#4A607A", zorder=3)
        for i, c in enumerate(r.columns):
            ax.annotate(c, (vol[i] * 100, mu[i] * 100), fontsize=7, xytext=(3, 3), textcoords="offset points")
        fm = frontier_curve(mu, cov)
        ax.plot(fm[:, 0] * 100, fm[:, 1] * 100, color="#1B365D", lw=2.2, label="Multi-asset frontier")
        rb = d["bench"]
        mub, covb, volb, _ = stats(rb)
        fb = frontier_curve(mub, covb)
        ax.plot(fb[:, 0] * 100, fb[:, 1] * 100, color="#B08D2A", lw=2.0, ls="--",
                label="S&P 500 + US aggregate bond (AGG)")
        # inefficient part of the two-asset curve (below its min-variance portfolio)
        grid = np.linspace(0, 1, 101)
        pts = []
        for g in grid:
            w = np.array([g, 1 - g])
            pts.append((port_vol(w, covb), port_ret(w, mub)))
        pts = np.array(pts)
        ax.plot(pts[:, 0] * 100, pts[:, 1] * 100, color="#B08D2A", lw=0.8, alpha=0.5)
        for t, mk in zip(VOL_TARGETS, ["o", "s", "D", "^"]):
            w = d["res"]["points"][t]
            if w is not None:
                ax.scatter([port_vol(w, cov) * 100], [port_ret(w, mu) * 100], marker=mk, s=55,
                           color="#9E2B25", zorder=4, label=f"Vol {int(t*100)}%")
        ws = d["res"]["maxsharpe"]
        ax.scatter([port_vol(ws, cov) * 100], [port_ret(ws, mu) * 100], marker="*", s=160, color="#1F7A6B",
                   zorder=5, label="Max Sharpe")
        ax.set_title(f"{title}\n{period_label(r)}", fontsize=10)
        ax.set_xlabel("Annualized volatility (%)")
        ax.set_ylabel("Annualized arithmetic mean return (%)")
        ax.grid(alpha=0.3)
        ax.legend(fontsize=7, loc="lower right")
    fig.suptitle("Historical efficient frontiers - historical sample, not a forecast",
                 fontsize=11)
    fig.tight_layout()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fig.savefig(path, dpi=130)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cache", default=None, help="directory with prices_daily.csv and tb3ms.csv")
    ap.add_argument("--no-chart", action="store_true")
    args = ap.parse_args()

    prices, tb = load_data(args.cache)
    rets = monthly_returns(prices)
    P = print

    main_r = add_tbill(common_window(rets, MAIN_ASSETS), tb)
    long_r = add_tbill(common_window(rets, LONG_ASSETS), tb)
    # benchmark over the same months
    bench_main = rets.loc[main_r.index, BENCH]
    bench_long = rets.loc[long_r.index, BENCH]
    assert not bench_main.isna().any().any() and not bench_long.isna().any().any()

    rf_main = rf_annual(tb, main_r.index)
    rf_long = rf_annual(tb, long_r.index)

    P("# Multi-asset efficient frontier / 多资产有效前沿\n")
    P(f"Main window / 主样本: {period_label(main_r)}; rf (avg TB3MS) = {pct(rf_main)}")
    P(f"Longer window / 较长样本: {period_label(long_r)}; rf (avg TB3MS) = {pct(rf_long)}\n")

    for label, r, rf, bench in [("MAIN", main_r, rf_main, bench_main), ("LONG", long_r, rf_long, bench_long)]:
        P(f"\n## {label}: asset statistics\n")
        P(asset_table(pd.concat([r, bench[["AGG"]]], axis=1), rf))
        P(f"\n## {label}: correlation matrix\n")
        P(corr_table(pd.concat([r, bench[["AGG"]]], axis=1)))

        res = run_universe(r, rf)
        mu, cov = res["mu"], res["cov"]
        risky = r.drop(columns=[TBILL])
        mur, covr, _, _ = stats(risky)
        wmv_r = min_variance(mur, covr)
        P(f"\nWithout the T-bill, the minimum-variance volatility of the risky assets is "
          f"{pct(port_vol(wmv_r, covr))}; any volatility target below that is infeasible without T-bills.")
        cols = list(r.columns)
        P(f"\n## {label}: frontier points\n")
        P("| Portfolio | Ann. E[r] | Ann. vol | Sharpe |")
        P("|---|---:|---:|---:|")
        rows = []
        d = describe(res["minvar"], mu, cov, rf)
        P(f"| Min variance | {pct(d['ret'])} | {pct(d['vol'])} | {d['sharpe']:.3f} |")
        rows.append(("Min var", res["minvar"]))
        for t in VOL_TARGETS:
            w = res["points"][t]
            d = describe(w, mu, cov, rf)
            if d is None:
                P(f"| Vol <= {pct(t,0)} | infeasible | | |")
            else:
                P(f"| Vol <= {pct(t,0)} | {pct(d['ret'])} | {pct(d['vol'])} | {d['sharpe']:.3f} |")
            rows.append((f"Vol {int(t*100)}%", w))
        d = describe(res["maxsharpe"], mu, cov, rf)
        P(f"| Max Sharpe | {pct(d['ret'])} | {pct(d['vol'])} | {d['sharpe']:.3f} |")
        rows.append(("Max Sharpe", res["maxsharpe"]))
        P(f"\nWeights (%)\n")
        P(weights_table(cols, rows))

        P(f"\n## {label}: comparison with S&P 500 + AGG\n")
        txt, _ = compare_block(r, bench, rf, label)
        P(txt)
        mub, covb, volb, _ = stats(bench)
        wb_mv = min_variance(mub, covb)
        P(f"\nStock+bond min-variance: vol {pct(port_vol(wb_mv, covb))}, E[r] {pct(port_ret(wb_mv, mub))}; "
          f"100% S&P 500 vol {pct(volb[0])}, E[r] {pct(mub[0])}; 100% AGG vol {pct(volb[1])}, E[r] {pct(mub[1])}")
        wbs = max_sharpe(mub, covb, rf)
        P(f"Stock+bond max Sharpe: E[r] {pct(port_ret(wbs, mub))}, vol {pct(port_vol(wbs, covb))}, "
          f"Sharpe {(port_ret(wbs, mub)-rf)/port_vol(wbs, covb):.3f}, weight S&P {wbs[0]*100:.1f}%")

        # robustness: 20% cap
        resc = run_universe(r, rf, cap=WEIGHT_CAP)
        P(f"\n## {label}: robustness, weight cap {int(WEIGHT_CAP*100)}% per asset\n")
        P("| Portfolio | Ann. E[r] | Ann. vol | Sharpe |")
        P("|---|---:|---:|---:|")
        rowsc = []
        for t in VOL_TARGETS:
            w = resc["points"][t]
            d = describe(w, mu, cov, rf)
            P(f"| Vol <= {pct(t,0)} | " + ("infeasible | | |" if d is None else f"{pct(d['ret'])} | {pct(d['vol'])} | {d['sharpe']:.3f} |"))
            rowsc.append((f"Vol {int(t*100)}%", w))
        d = describe(resc["maxsharpe"], mu, cov, rf)
        P(f"| Max Sharpe | {pct(d['ret'])} | {pct(d['vol'])} | {d['sharpe']:.3f} |")
        rowsc.append(("Max Sharpe", resc["maxsharpe"]))
        P("")
        P(weights_table(cols, rowsc))

        P(f"\n## {label}: equal-return comparison (volatility needed for the same expected return)\n")
        P("| Ann. E[r] | Multi-asset vol | Stock+bond vol | Vol reduction (pp) |")
        P("|---|---:|---:|---:|")
        sb_levels = [0.06, 0.09, 0.12, float(mub[0])]
        for lvl in sb_levels:
            wm_ = min_vol_at_return(mu, cov, lvl)
            wb_ = min_vol_at_return(mub, covb, lvl)
            vm = None if wm_ is None else port_vol(wm_, cov)
            vb = None if wb_ is None else port_vol(wb_, covb)
            red = "—" if (vm is None or vb is None) else f"{(vb - vm) * 100:.2f}"
            P(f"| {pct(lvl)} | {pct(vm)} | {pct(vb)} | {red} |")

        if label == "MAIN":
            # robustness: exclude BTC, same months
            nb = [c for c in cols if c != "BTC-USD"]
            rn = r[nb]
            resn = run_universe(rn, rf)
            mun, covn = resn["mu"], resn["cov"]
            P("\n## MAIN: robustness, Bitcoin excluded (same months)\n")
            P("| Portfolio | Ann. E[r] | Ann. vol | Sharpe |")
            P("|---|---:|---:|---:|")
            rowsn = []
            for t in VOL_TARGETS:
                w = resn["points"][t]
                d = describe(w, mun, covn, rf)
                P(f"| Vol <= {pct(t,0)} | " + ("infeasible | | |" if d is None else f"{pct(d['ret'])} | {pct(d['vol'])} | {d['sharpe']:.3f} |"))
                rowsn.append((f"Vol {int(t*100)}%", w))
            d = describe(resn["maxsharpe"], mun, covn, rf)
            P(f"| Max Sharpe | {pct(d['ret'])} | {pct(d['vol'])} | {d['sharpe']:.3f} |")
            rowsn.append(("Max Sharpe", resn["maxsharpe"]))
            P("")
            P(weights_table(nb, rowsn))
            txt, _ = compare_block(rn, bench, rf, "MAIN no BTC vs stock+bond")
            P("")
            P(txt)

        pairs = [("^SP500TR", "AGG"), ("^SP500TR", "GLD"), ("^SP500TR", "QQQ"), ("GLD", "SLV"),
                 ("^SP500TR", "VNQ"), ("XIC.TO", "^SP500TR")]
        if "BTC-USD" in cols:
            pairs += [("^SP500TR", "BTC-USD"), ("GLD", "BTC-USD")]
        txt, halves = split_corr_check(pd.concat([r, bench[["AGG"]]], axis=1), pairs)
        P(f"\n## {label}: correlation stability, halves {halves[0]:%Y-%m}..{halves[1]:%Y-%m} vs {halves[2]:%Y-%m}..{halves[3]:%Y-%m}\n")
        P(txt)

        if label == "MAIN":
            main_pack = {"rets": r, "bench": bench, "res": res}
        else:
            long_pack = {"rets": r, "bench": bench, "res": res}

    if not args.no_chart:
        make_chart(main_pack, long_pack, CHART_PATH)
        P(f"\nChart written to {os.path.relpath(CHART_PATH, HERE)}")


if __name__ == "__main__":
    sys.exit(main())
```

参考 / References：[底层信念](sections/core-beliefs.md)、[年度回顾](annual-review.md)、[资本资产定价模型](capm.md)、[Black-Litterman 模型](black-litterman.md)、[资产配置五档](asset-allocation-tiers.md)、[资产配置与分散投资](asset-allocation.md)、[汇率风险](currency-risk.md)、[大宗商品配置](commodities-allocation.md)。

---

> 信息整理，不是买卖建议。
> *Information summary, not buy/sell advice.*

[返回 README](README.md)
