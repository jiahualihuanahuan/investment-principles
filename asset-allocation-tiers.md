# 资产配置分档：五档风险配置
# Asset Allocation Tiers: Five Risk Profiles

> 草稿，待审阅。本文把资产配置整理成五档参考比例，说明每档的风险与回报关系、与「三根柱子」的衔接，以及如何按可承受回撤和近端现金流选档。五档比例是**示例参考档位**，个人实际目标比例为 **TBD**。文中所有回报、波动率、相关性和模拟结果都是**示例 / 历史参考范围，非未来预测（Illustrative / historical-style assumptions, not a forecast）**。
> *Draft for review. This note organizes asset allocation into five reference tiers and explains each tier's risk-return trade-off, its link to the "three pillars", and how to choose a tier by tolerable drawdown and near-term cash-flow needs. The five sets of weights are **illustrative reference tiers**; an individual's actual target weights are **TBD**. All returns, volatilities, correlations and simulation results below are **illustrative / historical-style assumptions, not a forecast**.*

---

## 一、五档资产配置
## Five Allocation Tiers

五档从极保守到极进取，逐步把债券和现金换成股票、REIT 等增长型资产。比例为整数百分比，每档合计 100%。
*The five tiers run from very conservative to very aggressive, gradually shifting bonds and cash into growth assets such as equities and REITs. Weights are whole percentages and each tier sums to 100%.*

| 档位 Tier | 股票 Equities | 债券 Bonds | REIT | 商品 Commodities | 现金 Cash | 合计 Total |
|---|---:|---:|---:|---:|---:|---:|
| 极保守 Very Conservative | 15% | 45% | 5% | 5% | 30% | 100% |
| 保守 Conservative | 35% | 40% | 5% | 5% | 15% | 100% |
| 稳健 / 均衡 Median (Moderate) | 55% | 25% | 8% | 7% | 5% | 100% |
| 进取 Aggressive | 75% | 10% | 8% | 5% | 2% | 100% |
| 极进取 Very Aggressive | 85% | 0% | 10% | 5% | 0% | 100% |

- **示例参考档位**：上表只是用来比较风险档次的参考比例，不是任何人的目标配置。个人实际比例取决于自身情况，为 **TBD**。
  *Illustrative reference tiers: the table is only a reference for comparing risk levels, not anyone's target allocation. Personal weights depend on individual circumstances and are **TBD**.*
- **组合内现金 ≠ 应急备用金**：表中的「现金」是组合内部的一部分。组合之外，仍按 [投资前先打好地基](sections/before-you-invest.md) 单独保留 **3–6 个月**基本生活开支的应急备用金。
  *Cash inside the portfolio is not the emergency fund: "Cash" in the table is a slice of the portfolio. Outside the portfolio, a separate emergency fund of **3–6 months** of essential living expenses is still kept, as in [Before You Invest](sections/before-you-invest.md).*
- **各类资产的角色**：股票是长期复利的核心引擎；债券和现金是缓冲与稳定来源；商品（尤其黄金）和 REIT 提供实物资产敞口与分散。见 [资产配置与分散投资](asset-allocation.md)、[章节摘要](sections/asset-allocation.md) 和 [大宗商品配置框架](commodities-allocation.md)。
  *Roles of each asset class: equities are the core engine of long-term compounding; bonds and cash are the cushion and the stable source; commodities (especially gold) and REITs add real-asset exposure and diversification. See [Asset Allocation](asset-allocation.md), the [section summary](sections/asset-allocation.md) and the [Commodities Allocation Framework](commodities-allocation.md).*

---

## 二、风险收益框架
## Risk-Return Framework

下表用第五节的示例假设，计算每档的组合预期年化回报（算术期望，w · μ）和年化波动率（√(wᵀΣw)），并列出 10 年模拟中年化回报的 P10–P90 区间作为「大致区间」。全部为示例 / 历史参考范围，非未来预测。
*Using the illustrative assumptions in section 5, the table computes each tier's expected annualized portfolio return (arithmetic expectation, w · μ) and annualized volatility (√(wᵀΣw)), and lists the P10–P90 range of annualized returns over the 10-year simulation as an approximate range. All figures are illustrative / historical-style ranges, not a forecast.*

| 档位 Tier | 预期年化回报 Expected annual return | 年化波动率 Annual volatility | 10 年年化回报 P10–P90 10-year annualized P10–P90 |
|---|---:|---:|---:|
| 极保守 Very Conservative | 4.30% | 4.64% | 2.33% – 6.25% |
| 保守 Conservative | 5.33% | 7.16% | 2.17% – 8.27% |
| 稳健 / 均衡 Median (Moderate) | 6.37% | 10.39% | 1.66% – 10.50% |
| 进取 Aggressive | 7.21% | 13.26% | 1.01% – 12.33% |
| 极进取 Very Aggressive | 7.70% | 15.02% | 0.55% – 13.39% |

「预期收益—波动率」关系（示例）：
*Expected return versus volatility (illustrative):*

```
预期年化回报 Expected return
7.70% |                                          ● 极进取 Very Aggressive
7.21% |                                    ● 进取 Aggressive
6.37% |                          ● 稳健 Moderate
5.33% |                ● 保守 Conservative
4.30% |        ● 极保守 Very Conservative
      +--------------------------------------------------→ 年化波动率 Volatility
        4.64%          7.16%        10.39%       13.26%       15.02%
```

- **进取档是在波动率轴上往上走**：从极保守到极进取，波动率从 4.64% 升到 15.02%，预期回报从 4.30% 升到 7.70%。选择更进取的档位，本质上是接受更大的短期波动，换取更高的长期预期回报。
  *Aggressive tiers move up the volatility axis: from very conservative to very aggressive, volatility rises from 4.64% to 15.02% and expected return from 4.30% to 7.70%. Choosing a more aggressive tier is, in essence, accepting larger short-term swings in exchange for a higher long-term expected return.*
- **区间变宽**：越进取的档位，10 年年化回报的 P10–P90 区间越宽，悲观一端越低。更高的预期回报并不保证在任何一个 10 年里都实现。
  *Wider ranges: the more aggressive the tier, the wider its P10–P90 range of 10-year annualized returns, and the lower its pessimistic end. A higher expected return is not guaranteed in any particular 10-year period.*
- **边际递减**：从进取到极进取，预期回报只增加 0.49 个百分点，波动率却增加 1.76 个百分点。越往上走，每多承担一单位波动换来的预期回报越少。
  *Diminishing increments: from aggressive to very aggressive, expected return rises by only 0.49 percentage points while volatility rises by 1.76 percentage points. Further up the scale, each extra unit of volatility buys less expected return.*

---

## 三、与「三根柱子」的衔接
## Connection to the Three Pillars

仓库在 [年度回顾](annual-review.md) 中把年度检查归纳为「三根柱子」：**敞口（实际配置偏离目标多少）、现金储备是否充足（3–6 个月基本生活开支）、风险资产能否跑赢通胀**。五档配置与后两根柱子直接相关，第一根柱子则决定选定档位之后如何维持。
*In [Annual Review](annual-review.md), the yearly check is organized as the "three pillars": **exposure (how far the actual allocation drifts from target), whether the cash reserve is sufficient (3–6 months of essential living expenses), and whether risk assets beat inflation**. The five tiers relate directly to the last two pillars, while the first pillar governs how a chosen tier is maintained.*

| 档位 Tier | 组合内现金 + 债券 Cash + bonds in portfolio | 现金储备要求 Cash reserve requirement | 长期跑赢通胀能力 Long-term ability to beat inflation |
|---|---|---|---|
| 极保守 Very Conservative | 75% | 组合外仍需 3–6 个月应急金；组合内现金比例高，波动小 / Still needs the 3–6 month fund outside; high cash weight, low volatility | 较弱：增长资产少，实际回报容易被通胀侵蚀 / Weaker: few growth assets, real return easily eroded by inflation |
| 保守 Conservative | 55% | 同上 / Same | 偏弱 / On the weak side |
| 稳健 / 均衡 Median (Moderate) | 30% | 同上 / Same | 中等 / Moderate |
| 进取 Aggressive | 12% | 同上；回撤更深，应急金更不能挪用 / Same; deeper drawdowns make the emergency fund even more important | 较强 / Stronger |
| 极进取 Very Aggressive | 0% | 同上；组合内没有现金缓冲，完全依赖组合外应急金 / Same; no cash cushion inside the portfolio, fully reliant on the outside emergency fund | 较强，但回撤最深 / Stronger, but with the deepest drawdowns |

- **现金储备**：无论选哪一档，组合外的 3–6 个月应急备用金都不变。档位越进取，越不能指望在下跌时动用应急金或被迫卖出。
  *Cash reserve: whichever tier is chosen, the separate 3–6 month emergency fund outside the portfolio stays the same. The more aggressive the tier, the less one can afford to tap the emergency fund or be forced to sell during a decline.*
- **增长引擎与通胀**：股票是长期复利的核心引擎，商品（尤其黄金）用于对冲通胀。极保守档现金和债券占比高、波动小，但长期抗通胀能力弱；极进取档权益敞口高、回撤深，但长期抗通胀能力强。
  *Growth engine and inflation: equities are the core engine of long-term compounding, and commodities (especially gold) hedge inflation. The very conservative tier holds mostly cash and bonds and has low volatility, but a weak long-term ability to beat inflation; the very aggressive tier has high equity exposure and deep drawdowns, but a strong long-term ability to beat inflation.*
- **敞口**：选定档位后，实际配置偏离目标达到流动资产 10 个绝对百分点、私募 / 非流动资产 20 个绝对百分点时恢复目标，见 [投资组合再平衡](rebalancing.md)。
  *Exposure: once a tier is chosen, targets are restored when drift reaches 10 absolute percentage points for liquid assets or 20 for private / illiquid assets; see [Portfolio Rebalancing](rebalancing.md).*

---

## 四、选档依据与自测清单
## How to Choose Your Tier & Self-Assessment

- **不按年龄机械分档**：不使用「100 减年龄」之类的公式。年龄只是参考，同样年龄的人，收入稳定性、负债、家庭责任和用钱时间都可能完全不同。
  *No mechanical age-based tiers: formulas such as "100 minus age" are not used. Age is only a reference; people of the same age can differ completely in income stability, debt, family responsibilities and when they need the money.*
- **按两个问题选档**：**可承受的最大回撤**（跌多少仍能拿住、不被迫卖出），以及**是否需要近端现金流**（未来几年是否要从这笔钱里取钱生活或支付大额开支）。可承受回撤越小、近端现金流需求越大，越靠近保守档；反之越靠近进取档。
  *Choose by two questions: **maximum tolerable drawdown** (how far the portfolio can fall while you still hold on and are not forced to sell), and **near-term cash-flow needs** (whether money will be withdrawn in the next few years for living costs or large expenses). The smaller the tolerable drawdown and the larger the near-term cash need, the closer to the conservative tiers; the opposite points toward the aggressive tiers.*

自测问题：
*Self-assessment questions:*

1. 如果组合一年内下跌 20%–40%，你会卖出、拿住，还是继续投入？只有能拿住的回撤，才是你真正可承受的回撤。
   *If the portfolio fell 20%–40% within a year, would you sell, hold, or keep investing? Only a drawdown you can hold through is one you can truly tolerate.*
2. 未来 3–5 年内，你是否需要从这笔钱中取出较大一部分（买房、教育、退休初期生活费）？
   *Within the next 3–5 years, will you need to withdraw a large part of this money (a home purchase, education, living costs early in retirement)?*
3. 组合之外，是否已经备好 3–6 个月基本生活开支的应急备用金，并且没有高息消费债？
   *Outside the portfolio, do you already have an emergency fund of 3–6 months of essential living expenses, and no high-interest consumer debt?*
4. 你的收入是否稳定，未来是否还有持续的新增储蓄可以投入？
   *Is your income stable, and will you keep adding new savings?*
5. 把第五节中该档「较差 10% 最大回撤」的数字代入：如果真的发生，你的生活计划和心态是否不受影响？
   *Take the "worst-decile maximum drawdown" for a tier from section 5: if it actually happened, would your plans and state of mind be unaffected?*

如果第 1、5 题的答案偏向「会卖出 / 会受影响」，或第 2 题答案为「是」，就应考虑更保守的档位。具体的回撤承受上限和个人目标比例：**TBD**。
*If the answers to questions 1 and 5 lean toward "would sell / would be affected", or question 2 is "yes", consider a more conservative tier. The specific drawdown limit and personal target weights: **TBD**.*

---

## 五、10 年蒙特卡洛情景模拟（示例）
## 10-Year Monte Carlo Simulation (Illustrative Example)

以下全部输入都是为说明计算方法而设定的**示例 / 历史参考范围，非未来预测**，不是任何指数或产品的历史统计，也不代表未来回报。
*All inputs below are **illustrative / historical-style assumptions, not a forecast**, chosen to show the calculation. They are not historical statistics of any index or product and do not represent future returns.*

**示例输入假设 / Illustrative input assumptions**

| 资产类别 Asset class | 算术预期年化回报 Arithmetic expected annual return | 年化波动率 Annual volatility |
|---|---:|---:|
| 股票 Equities | 8.0% | 16.0% |
| 债券 Bonds | 4.0% | 6.0% |
| REIT | 7.0% | 18.0% |
| 商品 Commodities | 4.0% | 16.0% |
| 现金 Cash | 2.5% | 1.0% |

示例相关性矩阵 / Illustrative correlation matrix：

| | 股票 Equities | 债券 Bonds | REIT | 商品 Commodities | 现金 Cash |
|---|---:|---:|---:|---:|---:|
| 股票 Equities | 1.00 | 0.10 | 0.65 | 0.20 | 0.00 |
| 债券 Bonds | 0.10 | 1.00 | 0.25 | 0.05 | 0.20 |
| REIT | 0.65 | 0.25 | 1.00 | 0.20 | 0.00 |
| 商品 Commodities | 0.20 | 0.05 | 0.20 | 1.00 | 0.00 |
| 现金 Cash | 0.00 | 0.20 | 0.00 | 0.00 | 1.00 |

- 相关性矩阵为正定（最小特征值约 0.330）。
  *The correlation matrix is positive definite (smallest eigenvalue about 0.330).*
- 初始本金 $100,000；10,000 条路径；10 年，按月推进共 120 步；随机种子 `numpy.random.default_rng(42)`。
  *Starting capital $100,000; 10,000 paths; 10 years in 120 monthly steps; random seed `numpy.random.default_rng(42)`.*
- 月度简单回报服从多元正态分布，月均值 = 年回报 ÷ 12，月协方差 = 年协方差 ÷ 12。五档共用同一组资产回报，因此是在相同情景下比较。
  *Monthly simple returns are multivariate normal, with monthly mean = annual return ÷ 12 and monthly covariance = annual covariance ÷ 12. All five tiers share the same asset-return draws, so they are compared on identical scenarios.*
- **再平衡假设**：每月末把组合恢复到该档目标比例（月度再平衡）。不计费用、税费、追加投入或提取；结果为名义金额，未扣除通胀。
  *Rebalancing assumption: the portfolio is reset to the tier's target weights at the end of every month (monthly rebalancing). No fees, taxes, contributions or withdrawals; results are nominal and not adjusted for inflation.*
- 最大回撤：在含初始本金的月度资产曲线上，计算从前期高点到之后低点的最大跌幅。
  *Maximum drawdown: on the monthly equity curve, including the starting capital, the largest fall from a prior peak to a later trough.*

**模拟结果 / Simulation results**（示例，非预测 / illustrative, not a forecast）

| 档位 Tier | 预期年化回报 Expected return | 年化波动率 Volatility | 期末 P10 Ending P10 | 期末 P50（中位数）Ending P50 (median) | 期末 P90 Ending P90 | 中位最大回撤 Median max drawdown | 较差 10% 最大回撤 Worst-decile max drawdown |
|---|---:|---:|---:|---:|---:|---:|---:|
| 极保守 Very Conservative | 4.30% | 4.64% | $125,947 | $152,429 | $183,322 | −6.71% | −10.62% |
| 保守 Conservative | 5.33% | 7.16% | $123,924 | $165,907 | $221,351 | −11.53% | −18.24% |
| 稳健 / 均衡 Median (Moderate) | 6.37% | 10.39% | $117,936 | $179,077 | $271,482 | −17.98% | −28.32% |
| 进取 Aggressive | 7.21% | 13.26% | $110,524 | $188,385 | $319,729 | −23.73% | −36.97% |
| 极进取 Very Aggressive | 7.70% | 15.02% | $105,645 | $192,830 | $351,424 | −27.17% | −42.01% |

「较差 10% 最大回撤」指只有 10% 的路径回撤比它更深（最大回撤分布的第 10 百分位）。
*"Worst-decile max drawdown" is the level that only 10% of paths exceed in severity (the 10th percentile of the maximum-drawdown distribution).*

**解读 / Reading the results**

- 中位数随档位上升：期末中位数从极保守的 $152,429 升到极进取的 $192,830。
  *The median rises with the tier: the median ending balance goes from $152,429 for very conservative to $192,830 for very aggressive.*
- 悲观一端方向相反：期末 P10 从极保守的 $125,947 降到极进取的 $105,645。进取档的好处主要体现在中位数和乐观一端，代价是悲观情景更差。
  *The pessimistic end moves the other way: ending P10 falls from $125,947 for very conservative to $105,645 for very aggressive. The benefit of aggressive tiers shows up mainly in the median and the optimistic end; the cost is a worse pessimistic case.*
- 回撤明显加深：较差 10% 最大回撤从 −10.62% 扩大到 −42.01%。这正是第四节用「可承受最大回撤」选档的原因。
  *Drawdowns deepen clearly: the worst-decile maximum drawdown widens from −10.62% to −42.01%. This is why section 4 chooses a tier by maximum tolerable drawdown.*
- 结果完全取决于示例输入；换成其他回报、波动率或相关性假设，数字会改变。
  *Results depend entirely on the illustrative inputs; different return, volatility or correlation assumptions would change the numbers.*

**复核代码 / Verification code**

```python
import numpy as np

mu = np.array([0.080, 0.040, 0.070, 0.040, 0.025])    # 股票 债券 REIT 商品 现金
vol = np.array([0.160, 0.060, 0.180, 0.160, 0.010])
corr = np.array([
    [1.00, 0.10, 0.65, 0.20, 0.00],
    [0.10, 1.00, 0.25, 0.05, 0.20],
    [0.65, 0.25, 1.00, 0.20, 0.00],
    [0.20, 0.05, 0.20, 1.00, 0.00],
    [0.00, 0.20, 0.00, 0.00, 1.00],
])
cov = np.outer(vol, vol) * corr
tiers = {
    "Very Conservative": [15, 45, 5, 5, 30],
    "Conservative":      [35, 40, 5, 5, 15],
    "Moderate":          [55, 25, 8, 7, 5],
    "Aggressive":        [75, 10, 8, 5, 2],
    "Very Aggressive":   [85, 0, 10, 5, 0],
}
N, YEARS, STEPS, START = 10_000, 10, 12, 100_000.0
rng = np.random.default_rng(42)
z = rng.standard_normal((N, YEARS * STEPS, 5))
m_ret = mu / STEPS + z @ np.linalg.cholesky(cov / STEPS).T

for name, v in tiers.items():
    assert sum(v) == 100
    w = np.array(v) / 100
    wealth = START * np.cumprod(1 + m_ret @ w, axis=1)
    curve = np.concatenate([np.full((N, 1), START), wealth], axis=1)
    mdd = (curve / np.maximum.accumulate(curve, axis=1) - 1).min(axis=1)
    p10, p50, p90 = np.percentile(wealth[:, -1], [10, 50, 90])
    ann = (np.array([p10, p50, p90]) / START) ** (1 / YEARS) - 1
    print(name, f"E[r]={w @ mu:.4f}", f"vol={np.sqrt(w @ cov @ w):.4f}",
          f"P10={p10:,.0f} P50={p50:,.0f} P90={p90:,.0f}",
          f"medMDD={np.percentile(mdd, 50):.4f} worst10MDD={np.percentile(mdd, 10):.4f}",
          f"annP10-P90={ann[0]:.4f}..{ann[2]:.4f}")
```

---

## 六、待定事项
## Open Items (TBD)

- 个人实际目标比例，以及个人可承受的最大回撤上限：**TBD**。
  *Personal target weights and the personal maximum tolerable drawdown: **TBD**.*
- 用于替换示例输入的历史数据来源、时间窗口与币种：**TBD**。
  *Historical data source, window and currency to replace the illustrative inputs: **TBD**.*

参考 / References：[资产配置与分散投资](asset-allocation.md)、[章节摘要](sections/asset-allocation.md)、[大宗商品配置框架](commodities-allocation.md)、[年度回顾](annual-review.md)、[投资前先打好地基](sections/before-you-invest.md)、[投资组合再平衡](rebalancing.md)。

---

> 信息整理，不是买卖建议。
> *Information summary, not buy/sell advice.*

[返回 README](README.md)
