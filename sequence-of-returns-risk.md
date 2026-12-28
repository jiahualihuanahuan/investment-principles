# 回报顺序风险：退休提款期的顺序本身就是风险
# Sequence of Returns Risk: In Retirement, the Order Itself Is a Risk

> 草稿，待审阅。本文整理**回报顺序风险（sequence of returns risk）**：退休后按固定金额提款时，同样一组年度回报，下跌发生在前期还是后期，结果可以差很多。文中两个数值演算都是**示例数据（illustrative）**，不是历史回测，也不代表任何产品的预期回报。通胀在 [为什么要投资](sections/why-invest.md) 和 [底层信念](sections/core-beliefs.md) 里只点到为止（现金购买力会被通胀侵蚀），没有展开实际利率和现金等价物的实际收益，因此本文第六节补一小节。提取的税务顺序见 [退休后账户提取顺序](retirement-withdrawal-sequence.md)。
> *Draft for review. This note covers **sequence of returns risk**: when a fixed dollar amount is withdrawn after retirement, the same set of annual returns can produce very different outcomes depending on whether the down years come early or late. Both numerical examples are **illustrative data**, not historical backtests, and not expected returns of any product. Inflation is only touched on briefly in [Why Invest](sections/why-invest.md) and [Core Beliefs](sections/core-beliefs.md) (idle cash loses purchasing power), without developing real interest rates or the real return on cash equivalents, so section 6 adds a short subsection. For the tax order of withdrawals, see [Retirement Withdrawal Sequence](retirement-withdrawal-sequence.md).*

---

## 一、定义：什么是回报顺序风险
## What Is Sequence of Returns Risk

- **同样的平均回报，不同的顺序**：退休后如果每年提取固定金额，长期平均回报相同，并不保证结果相同。下跌集中在提款期的头几年，和集中在后几年，期末余额可以相差很大。
  *Same average return, different order: if a fixed amount is withdrawn each year after retirement, the same long-run average return does not guarantee the same outcome. Losses concentrated in the first years of withdrawals versus the later years can leave very different ending balances.*
- **前期下跌：在低点卖出更多份额**：头几年连续下跌时，为了拿出同样的生活费，必须卖出更多份额，这相当于定投的反面（reverse dollar-cost averaging）。本金被削薄之后，后面即使反弹，也是在更小的本金上反弹，很难追回。
  *Early declines mean selling more units at low prices: when the first years fall in a row, the same living expenses require selling more units, the reverse of dollar-cost averaging. Once principal has been cut down, a later rebound works on a smaller base and is hard to catch up.*
- **后期下跌：账户已经滚大**：如果先涨后跌，前期上涨让账户变大，后期下跌发生在已经较大的余额上，并且此前已经取出了几年生活费，对能否维持提款的影响小得多。
  *Late declines hit a portfolio that has already grown: if gains come first, the account is larger before the decline, and several years of living expenses have already been withdrawn, so the effect on sustaining withdrawals is much smaller.*
- **顺序本身是独立于平均回报的风险**：没有提款时，回报的先后顺序不改变期末结果，因为乘法可以交换。一旦每年有固定金额流出，顺序就单独决定结果。积累期的定投反而受益于前期下跌（低价买入更多份额）；提款期正好相反。
  *The order is a risk separate from the average return: with no withdrawals, the order of returns does not change the ending result, because multiplication commutes. Once a fixed amount leaves each year, the order alone changes the outcome. Dollar-cost averaging during accumulation actually benefits from early declines (more units bought cheaply); the withdrawal phase is the opposite.*

---

## 二、数值演算 1：100 万本金、每年提 5 万的两种顺序
## Numerical Example 1: $1,000,000 and $50,000 a Year, Two Orders

**示例数据。** 期初本金 **$1,000,000**，每年固定提取 **$50,000**。
*Illustrative data. Starting capital **$1,000,000**; fixed withdrawal **$50,000** each year.*

**提款时点约定（两种顺序完全相同）**：每年**年末**提取，即先计入当年回报，再提取 $50,000：

```
年末余额 = 年初余额 × (1 + 当年回报) − 50,000
Ending balance = Starting balance × (1 + return for the year) − 50,000
```

*Withdrawal timing (identical for both sequences): the withdrawal is taken at the **end of each year**, after that year's return is applied.*

两组回报是同一组数字的相反顺序：
*The two sequences are the same five returns in reverse order:*

- **顺序 A（前期下跌 / early drawdown）**：−10%、−10%、−5%、+8%、+8%
- **顺序 B（后期下跌 / late drawdown）**：+8%、+8%、−5%、−10%、−10%

**先看市场本身**：两组的算术平均回报都是 (−10% − 10% − 5% + 8% + 8%) ÷ 5 = **−1.80%**；五年累计增长倍数都是 0.90 × 0.90 × 0.95 × 1.08 × 1.08 = **0.8975448**，即累计 **−10.25%**，几何平均回报 **−2.14%**。如果**不提款**，两种顺序五年后都剩 $1,000,000 × 0.8975448 = **$897,544.80**。差别只在提款之后才出现。
*First, the market itself: both orders have an arithmetic average return of (−10% − 10% − 5% + 8% + 8%) ÷ 5 = **−1.80%**. Both have a five-year growth factor of 0.90 × 0.90 × 0.95 × 1.08 × 1.08 = **0.8975448**, a cumulative **−10.25%**, and a geometric average return of **−2.14%**. With **no withdrawals**, both orders would end at $1,000,000 × 0.8975448 = **$897,544.80**. The gap appears only once withdrawals are made.*

### 顺序 A：前期下跌
### Sequence A: Early Drawdown

| 年 Year | 年初余额 Start | 当年回报 Return | 回报后、提款前 After return, before withdrawal | 年末提取 Withdrawal | 年末余额 End |
|---|---:|---:|---:|---:|---:|
| 1 | $1,000,000.00 | −10% | $900,000.00 | $50,000 | $850,000.00 |
| 2 | $850,000.00 | −10% | $765,000.00 | $50,000 | $715,000.00 |
| 3 | $715,000.00 | −5% | $679,250.00 | $50,000 | $629,250.00 |
| 4 | $629,250.00 | +8% | $679,590.00 | $50,000 | $629,590.00 |
| 5 | $629,590.00 | +8% | $679,957.20 | $50,000 | **$629,957.20** |

### 顺序 B：后期下跌
### Sequence B: Late Drawdown

| 年 Year | 年初余额 Start | 当年回报 Return | 回报后、提款前 After return, before withdrawal | 年末提取 Withdrawal | 年末余额 End |
|---|---:|---:|---:|---:|---:|
| 1 | $1,000,000.00 | +8% | $1,080,000.00 | $50,000 | $1,030,000.00 |
| 2 | $1,030,000.00 | +8% | $1,112,400.00 | $50,000 | $1,062,400.00 |
| 3 | $1,062,400.00 | −5% | $1,009,280.00 | $50,000 | $959,280.00 |
| 4 | $959,280.00 | −10% | $863,352.00 | $50,000 | $813,352.00 |
| 5 | $813,352.00 | −10% | $732,016.80 | $50,000 | **$682,016.80** |

**结果**：五年共提取 5 × $50,000 = $250,000。
*Result: total withdrawn over five years is 5 × $50,000 = $250,000.*

| 项目 Item | 顺序 A（前期下跌） | 顺序 B（后期下跌） |
|---|---:|---:|
| 第 5 年年末余额 Year-5 ending balance | $629,957.20 | $682,016.80 |
| 相对期初本金 vs. starting capital | −37.00% | −31.80% |

- **差额**：$682,016.80 − $629,957.20 = **$52,059.60**。这相当于顺序 A 期末余额的 **8.26%**（$52,059.60 ÷ $629,957.20），或顺序 B 期末余额的 **7.63%**（$52,059.60 ÷ $682,016.80）。
  *Difference: $682,016.80 − $629,957.20 = **$52,059.60**. That is **8.26%** of Sequence A's ending balance ($52,059.60 ÷ $629,957.20), or **7.63%** of Sequence B's ending balance ($52,059.60 ÷ $682,016.80).*
- **为什么**：顺序 A 在第 1、2 年下跌时，每年仍要取出 $50,000，等于在低净值时卖掉更多份额；第 4、5 年各 +8% 是在约 $63 万的余额上增长，两年合计只增加了约 $700。顺序 B 的两次 +8% 发生在超过 $100 万的余额上，后期下跌时已经取出了前几年的生活费。
  *Why: in Sequence A, $50,000 still has to come out in the down years 1 and 2, which means selling more units at a low value. The +8% years 4 and 5 grow a balance of about $630,000 and add only about $700 in total over those two years. In Sequence B, the two +8% years happen on a balance above $1,000,000, and by the late decline several years of living expenses have already been withdrawn.*
- **复核**：每一行都可以手算，例如顺序 A 第 3 年：$715,000.00 × 0.95 = $679,250.00，$679,250.00 − $50,000 = $629,250.00。若改为**年初**提款（先提 $50,000，再计当年回报），期末余额会不同，但两种顺序的差额在这个例子里仍是 $52,059.60；本文表格一律按年末提款。
  *Check: every row can be verified by hand. For example, Sequence A, year 3: $715,000.00 × 0.95 = $679,250.00, then $679,250.00 − $50,000 = $629,250.00. If withdrawals were instead taken at the **start** of each year (withdraw $50,000 first, then apply the year's return), the ending balances would differ, but in this example the gap between the two orders is still $52,059.60. All tables here use end-of-year withdrawals.*

---

## 三、Covered Call / 收入型策略的特殊之处
## The Nuance with Covered Call / Income-Oriented Strategies

- **Jenny 的观点：分配再稳，本质仍是从账户抽钱**。covered call ETF 的 distribution 看起来稳定，但它来自账户总资产：基金把权利金、股息或资本返还给持有人，支付后基金净值相应下降。尤其在净值下跌的年份，分配本身就会进一步降低净值，其中也可能包含资本返还（ROC）。分配不是账户之外额外长出来的钱。
  *Jenny's view: however steady the distribution, it is still money taken out of the account. A covered call ETF's distribution may look stable, but it comes from the fund's total assets: the fund pays option premiums, dividends, or capital back to holders, and its net asset value falls accordingly when it pays. In a year when the NAV is already falling, the distribution itself lowers the NAV further, and part of it may be return of capital (ROC). A distribution is not extra money created outside the account.*
- **生活费超过分配时，缺口照样要卖份额**。下跌年份如果生活费高于当年收到的 distribution，缺口部分仍然要卖出份额来补足。卖出发生在低点，所以回报顺序风险依然存在。
  *If living costs exceed the distribution, the gap still requires selling units. In a down year, if living expenses are higher than the distribution received, the shortfall still has to be covered by selling units. Those sales happen at low values, so sequence of returns risk is still there.*
- **真正的区别是回撤深浅，不是有没有顺序风险**。covered call 卖出看涨期权，用牺牲部分上涨弹性（upside cap）换取权利金；权利金在下跌时提供一定缓冲，回撤通常比对应的纯指数浅。缓冲可以减轻前期下跌的伤害，但**不能消除**回报顺序风险。回撤能浅多少取决于具体产品和市场路径，本文不给数字：**TBD**。
  *The real difference is how deep the drawdown is, not whether sequence risk exists. A covered call strategy sells call options and gives up part of the upside (an upside cap) in exchange for option premium. The premium provides some cushion in a decline, and drawdowns are usually shallower than those of the corresponding plain index. That cushion can soften an early decline, but it **does not eliminate** sequence of returns risk. How much shallower the drawdown is depends on the product and the market path; no figure is given here: **TBD**.*
- **和已有笔记的关系**：[收入型投资策略](income-oriented-strategy.md) 提到持续现金流可以减少在低谷被迫卖出。这一点成立的前提是分配足以覆盖开支；若分配不够，缺口仍会触发赎回。
  *Relation to an existing note: [Income-Oriented Investing Strategy](income-oriented-strategy.md) notes that steady cash flow can reduce forced selling at a low point. That holds when distributions are enough to cover expenses; if they are not, the shortfall still triggers redemptions.*

### 数值演算 2：分配 6%，但价格跌 15% 的一年
### Numerical Example 2: A 6% Distribution in a Year the Price Falls 15%

**示例数据。** 年初组合 **$1,000,000**，当年需要的生活费 **$80,000**。
*Illustrative data. Portfolio at the start of the year **$1,000,000**; living expenses needed that year **$80,000**.*

**口径约定**：
*Conventions:*

- 价格回报 **−15%** 指分配支付**之后**的单位净值相对年初下降 15%。因此年末、支付分配后的持仓市值 = $1,000,000 × (1 − 15%) = **$850,000**。
  *The price return of **−15%** is the decline in NAV per unit, **after** the distribution is paid, relative to the start of the year. The holding's value at year-end, after the distribution, is $1,000,000 × (1 − 15%) = **$850,000**.*
- 年化分配 **6%** 按**年初**市值计算：全年现金分配 = $1,000,000 × 6% = **$60,000**，已支付给投资者，不留在净值中，也不再投资。
  *The annualized distribution of **6%** is measured on the **starting** value: cash distributed for the year = $1,000,000 × 6% = **$60,000**, paid to the investor, no longer inside the NAV, and not reinvested.*
- 生活费在年末一次性支付，先用分配，不够再卖份额。不考虑税费。
  *Living expenses are paid once at year-end, first from the distribution, then by selling units if needed. Taxes are ignored.*

| 步骤 Step | 计算 Calculation | 金额 Amount |
|---|---|---:|
| 年初市值 Starting value | — | $1,000,000 |
| 价格回报 Price return | −15% | — |
| 支付分配后的持仓市值 Holding value after distribution | $1,000,000 × (1 − 15%) | $850,000 |
| 全年现金分配 Cash distribution | $1,000,000 × 6% | $60,000 |
| 花费前的总资产 Total wealth before spending | $850,000 + $60,000 | $910,000 |
| 当年总回报 Total return | $910,000 ÷ $1,000,000 − 1 = −15% + 6% | **−9%** |
| 生活费 Living expenses | — | $80,000 |
| 缺口，需额外卖出份额 Shortfall, extra units to sell | $80,000 − $60,000 | **$20,000** |
| 额外赎回后剩余本金 Principal left after the extra redemption | $850,000 − $20,000 | **$830,000** |

- **结论**：分配率 6% 看起来不低，但价格跌 15% 时，当年总回报是 **−9%**。分配 $60,000 只覆盖了 $80,000 生活费的四分之三，剩下 **$20,000** 仍要在低点卖出份额。剩余本金 **$830,000**，比年初少 17%。如果之后反弹，是在这 $830,000 上反弹。
  *Conclusion: a 6% distribution rate looks meaningful, but with a 15% price decline the total return for the year is **−9%**. The $60,000 distribution covers only three quarters of the $80,000 of living expenses, and the remaining **$20,000** still has to be raised by selling units at a low value. Principal left is **$830,000**, 17% below the start of the year. Any later rebound works on that $830,000.*
- 若生活费不超过 $60,000，这一年就不必卖份额。这正是下一节解法一的条件。
  *If living expenses did not exceed $60,000, no units would need to be sold that year. That is the condition behind mitigation 1 in the next section.*

---

## 四、两个务实解法
## Two Practical Mitigations

1. **解法一：让 distribution 完全覆盖日常必须开支**。如果组合的分配足以支付必须开支，下跌年份就可以只花现金流、不卖份额，避免在低点赎回。前提是分配本身可持续：高分配率不等于高总回报，分配也可能下调或包含资本返还。分配能否长期覆盖开支，要看总回报，而不只看分配率。Jenny 的必须开支金额与组合分配水平：**TBD**。
   *Mitigation 1: have distributions fully cover essential living expenses. If the portfolio's distributions can pay essential spending, a down year can be funded from cash flow alone, without selling units at a low point. The condition is that the distribution is sustainable: a high distribution rate is not the same as a high total return, and distributions can be cut or include return of capital. Whether distributions can cover expenses over time depends on total return, not the distribution rate alone. Jenny's essential spending and the portfolio's distribution level: **TBD**.*
2. **解法二：保留 2–3 年现金垫**。在退休初期或提款期，单独留出约 **2–3 年**必须开支的现金或现金等价物（例如短期国库券，见 [现金管理](cash-management.md)）。下跌年份优先花现金垫，不在低点卖出投资份额；市场回暖的年份再把现金垫补回。现金垫有明确上限（2–3 年开支），用完或市场恢复后按规则补充，不是无限期持有现金。现金垫放在哪类产品、补回的具体触发条件：**TBD**。
   *Mitigation 2: keep a 2–3 year cash buffer. Early in retirement or during the withdrawal phase, set aside about **2–3 years** of essential spending in cash or cash equivalents (for example short-term Treasury bills; see [Cash Management](cash-management.md)). In down years, spend the buffer first instead of selling invested units at a low point, and refill the buffer in years when markets recover. The buffer has a clear ceiling (2–3 years of spending) and is refilled by rule after use or recovery; it is not an open-ended cash holding. Which product holds the buffer, and the exact trigger for refilling it: **TBD**.*

两个解法可以同时使用：分配覆盖一部分开支，现金垫覆盖分配不足的下跌年份。
*The two can be combined: distributions cover part of spending, and the cash buffer covers down years when distributions fall short.*

---

## 五、和退休提取顺序的关系
## Relation to the Retirement Withdrawal Sequence

- 回报顺序风险讲的是**什么时候被迫卖出**；[退休后账户提取顺序](retirement-withdrawal-sequence.md) 讲的是**从哪个账户提取、税负如何平滑**。两者可以一起考虑：下跌年份用现金垫或 TFSA 补生活费，可以同时避免低点赎回和推高当年应税收入。具体衔接规则：**TBD**。
  *Sequence of returns risk is about **when units are forced to be sold**; [Retirement Withdrawal Sequence](retirement-withdrawal-sequence.md) is about **which account to withdraw from and how to smooth tax**. They can be considered together: funding living costs from a cash buffer or a TFSA in a down year can avoid both selling at a low point and raising that year's taxable income. The exact combined rule: **TBD**.*

---

## 六、通胀：现金等价物的实际收益
## Inflation: The Real Return on Cash Equivalents

[为什么要投资](sections/why-invest.md) 和 [底层信念](sections/core-beliefs.md) 只说明现金会因通胀失去购买力、通胀是法币体系的结构性常态，没有展开实际利率。这里补上与现金垫有关的部分。
*[Why Invest](sections/why-invest.md) and [Core Beliefs](sections/core-beliefs.md) only say that cash loses purchasing power to inflation and that inflation is structural under fiat money; they do not develop real interest rates. This section adds the part that relates to the cash buffer.*

- **实际利率**：实际利率约为名义利率减去通胀率。更精确的写法是 (1 + 名义利率) ÷ (1 + 通胀率) − 1。当通胀率高于现金等价物的名义收益率时，实际利率为负，持有现金等价物的**实际收益为负**：名义金额不变或略增，能买到的东西变少。
  *Real interest rate: the real rate is approximately the nominal rate minus inflation. More precisely, (1 + nominal rate) ÷ (1 + inflation rate) − 1. When inflation is higher than the nominal yield on cash equivalents, the real rate is negative and holding cash equivalents produces a **negative real return**: the nominal amount stays flat or rises slightly, but it buys less.*
- **示例数据**：假设现金等价物名义收益率 2%，通胀率 3%，则实际收益 = 1.02 ÷ 1.03 − 1 = **−0.97%**。$100,000 一年后名义上变成 $102,000，按年初购买力计算约为 $102,000 ÷ 1.03 = **$99,029**。当前的国库券收益率和通胀率未在本文核对：**TBD**。
  *Illustrative data: assume a 2% nominal yield on cash equivalents and 3% inflation. The real return = 1.02 ÷ 1.03 − 1 = **−0.97%**. $100,000 becomes $102,000 in nominal terms after one year, which is about $102,000 ÷ 1.03 = **$99,029** in starting-year purchasing power. Current T-bill yields and inflation were not checked for this note: **TBD**.*
- **与“不囤现金等机会”的关系**：因为现金等价物在实际利率为负时会持续损失购买力，而且没有人能可靠地判断何时入场，所以积累期的纪律是**不择时，也不囤积现金等待机会**（见 [收入型投资策略](income-oriented-strategy.md) 与 [底层信念](sections/core-beliefs.md)），让资金留在市场中。
  *Link to "do not hoard cash waiting for opportunities": because cash equivalents keep losing purchasing power when the real rate is negative, and because no one can reliably judge when to enter, the discipline during accumulation is **not to time the market and not to hoard cash waiting for an opportunity** (see [Income-Oriented Investing Strategy](income-oriented-strategy.md) and [Core Beliefs](sections/core-beliefs.md)), and to keep money invested.*
- **2–3 年现金垫不是囤现金**：退休现金垫的目的不是等待更好的买点，而是避免在下跌年份被迫卖出份额。它有固定上限（约 2–3 年必须开支），只在提款期使用，并在使用后或市场回暖时补回；超出这个上限的现金仍然承担通胀侵蚀和踏空成本。因此现金垫是**有上限的风险管理工具**，与“不囤现金等机会”并不矛盾。
  *A 2–3 year cash buffer is not cash hoarding: the retirement buffer is not there to wait for a better entry point, but to avoid being forced to sell units in a down year. It has a fixed ceiling (about 2–3 years of essential spending), is used during the withdrawal phase, and is refilled after use or when markets recover. Cash beyond that ceiling still bears inflation erosion and the cost of missing market gains. The buffer is therefore a **bounded risk-management tool**, and it does not contradict "do not hoard cash waiting for opportunities".*

---

## 七、说明
## Notes

- 两个数值演算和通胀示例都是为说明机制而构造的**示例数据**，不是历史数据，也不代表任何 ETF 或策略的未来表现。
  *Both numerical examples and the inflation example are **illustrative data** built to show the mechanism. They are not historical data and do not represent the future performance of any ETF or strategy.*
- 标为 **TBD** 的项目：covered call 相对指数的回撤差异、Jenny 的必须开支与分配水平、现金垫的产品与补回触发条件、与提取税务顺序的衔接规则、当前国库券收益率与通胀率。
  *Items marked **TBD**: how much shallower covered call drawdowns are versus the index, Jenny's essential spending and distribution level, the product and refill trigger for the cash buffer, the combined rule with the tax withdrawal order, and current T-bill yields and inflation.*
- 本文不含个人持仓或配置比例。
  *This note contains no personal holdings or allocation weights.*

参考 / References：[为什么要投资](sections/why-invest.md)、[底层信念](sections/core-beliefs.md)、[收入型投资策略](income-oriented-strategy.md)、[现金管理](cash-management.md)、[退休后账户提取顺序](retirement-withdrawal-sequence.md)。

---

> 信息整理，不是买卖建议。
> *Information summary, not buy/sell advice.*

[返回 README](README.md)
