# 投资组合再平衡
# Portfolio Rebalancing

> 草稿，待审阅。再平衡（rebalancing）的主要目的是维持预先设定的风险水平，而不是预测市场或保证更高收益。不构成投资建议。
> *Draft for review. Rebalancing primarily maintains a pre-set risk level; it does not predict markets or guarantee higher returns. Not investment advice.*

---

## Google Drive 资料要点
## Takeaways from Google Drive

以下来自 Google Drive 的 **Shepherd Capital Markets** 文件夹（未找到完全同名的 “Shepherd Capital” 文件夹），以及该文件夹以外的个人投资笔记。

**Shepherd Capital Markets**
- **《“散户赚大钱”复盘  调仓思路与再平衡  Excel更新  观众问题.srt》**：仓位上涨后权重过大，会改变整个组合的风险；减仓是为了恢复风险水平，不代表看空该资产。该例中，UNH 从目标 13% 升至 31%，计划减仓；Apple 仅从 15% 升至 16%，不调整。高波动资产下跌后，可按原定权重补回。
- **《美股大盘没怎么跌，个股先下了地狱：美股被套怎么办？.srt》**：买入前就定好目标权重，按规则而非浮盈浮亏或恐惧做决定。上涨超配则卖出，下跌低配则买入；补仓的前提是最初买入的理由和基本面没有改变。
- **《核心卫星组合：一个能帮你“活下去”的核心投资概念.srt》**：介绍了核心卫星组合的带宽再平衡（band rebalancing）。该视频的示例中，再平衡组合收益低于集中持有的组合，但波动率和最大回撤明显更低。两个组合的初始配置也不同，因此差异不完全来自再平衡。
- **《如何给仓位分配权重与计算风险指标： Covariance Matrix Part 1.srt》**：再平衡是为了保持模型组合的权重、波动率和方差（variance），同时考虑资产之间的相关性。
- **《要了老命了！纳指暴跌进入技术性熊市，这是我下一步的安排.srt》**：为每类资产设定下限、目标和上限；降低超配资产的权重，也可以通过增持低配资产来实现，而不必卖出。

**其他 Google Drive 笔记**
- **investment-notes-v2.pdf**：先定目标配置，再用新资金顺手再平衡。需要现金时，先用短期政府债券，再通过反向定投（reverse DCA）分批卖出超配资产。
- **Long-Term Investment Plan: General Wealth Building (5–10 Years)**：每月新增资金优先投向低配资产，或使用内部自动再平衡的一站式资产配置 ETF（all-in-one ETF）。

---

## 1. 触发条件
## Trigger Conditions

**统一阈值规则：** 当资产权重相对目标权重的绝对百分点偏离（absolute percentage-point drift）达到以下阈值时，恢复目标权重：**每日可交易的流动性资产为 10 个绝对百分点**，**私募另类 / 非流动性资产为 20 个绝对百分点**。

- **定期再平衡（Time-based / calendar rebalancing）**：在固定日期恢复目标权重。
- **阈值再平衡（Threshold-based rebalancing）**：达到上述统一阈值时恢复目标权重。
- **混合方式（Hybrid，默认）**：每季度检查一次，达到上述统一阈值时再平衡。

*Rebalance when absolute drift from target weight reaches 10 percentage points for daily-tradable liquid assets or 20 percentage points for private alternatives and illiquid positions.*

---

## 2. 频率
## Frequency

默认每季度检查一次（quarterly review）。

*Default: review quarterly.*

---

## 3. 税务成本（加拿大）
## Tax Cost in Canada

| 账户 | 账户内买卖再平衡 | 说明 |
|---|---|---|
| **TFSA** | 不产生资本利得税 | 合格投资的收益和提款一般免税；账户内亏损不能抵扣其他资本利得。 |
| **RRSP** | 不产生当期资本利得税 | 账户内递延增长；提款一般按普通收入全额征税，且通常不恢复供款额度。 |
| **非注册账户（Non-registered）** | 卖出增值资产会产生应税资本利得 | 资本利得计入比例（inclusion rate）为 **50%**，计入部分按边际税率征税。加拿大政府于 2025 年取消了提高计入比例的提案。 |

- **成本计算**：按加拿大的平均调整成本（adjusted cost base, ACB）计算，合并所有非注册账户中相同资产的成本，并以加元记录。利息通常按普通收入征税；股息和基金分配即使再投资，也可能产生当期税款。
- **资本亏损**：资本亏损一般只能抵扣资本利得；净资本亏损通常可向前结转 3 年或无限期向后结转。
- **表面亏损规则（Superficial loss rule）**：若本人或关联人士（如配偶）在亏损卖出前 30 天至后 30 天内买入相同或等同资产，并在卖出后第 30 天仍持有，该亏损可能不能当期抵扣。本人在非注册账户重新买入时，被拒绝的亏损通常加入替代资产的 ACB；若在 TFSA 或 RRSP 中重新买入，该亏损可能永久无法抵扣。自动股息再投资（DRIP）和定投也可能触发此规则。
- **资产位置（Asset location）**：利息收入较高的债券可优先考虑放在注册账户；具体安排还需考虑各账户额度、外国预扣税和整体配置。应按所有账户合计的权重管理组合。
- **税务意识再平衡（Tax-aware rebalancing）**：优先用新资金和分红买入低配资产；需要卖出时，优先在 TFSA/RRSP 内调整；在非注册账户中，可考虑用已实现亏损抵扣利得，或只调回允许区间的边界（partial rebalancing），以减少卖出金额。

参考：[CRA T4037 Capital Gains](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4037.html)、[安大略省税率（TaxTips）](https://www.taxtips.ca/taxrates/on.htm)。税务规则可能变化，执行前请核对 CRA 最新规定。

*Rebalancing inside a TFSA or RRSP does not trigger current capital gains tax. RRSP withdrawals are generally taxed as income. Non-registered sales can realize capital gains, 50% of which are taxable.*

---

## 4. 与 DCA 的关系
## Relationship with DCA

- **现金流再平衡（Cash-flow rebalancing）**：每次定期定额投资（dollar-cost averaging, DCA）时，把新增资金优先投向低于目标权重的资产。
- **分红再投资**：关闭自动原资产再投资，或手动将分红和利息投向低配资产。注意：非注册账户中的分红和利息即使再投资，通常仍需当期纳税。
- **示例**：组合总值 $100,000，其中股票 $65,000、债券 $35,000。新增 $5,000 全部买入债券后，股票占 65/105 ≈ 61.9%，无需卖出。
- **局限**：当组合规模远大于新增资金，或市场急跌急涨时，仅靠现金流可能不足以恢复目标；此时达到统一阈值即卖出调整。
- **提款阶段**：反向定投（reverse DCA），优先卖出超配资产以满足现金需求。

第 5 节的模拟不包含新增资金，因此没有量化 DCA 的效果。

*Direct DCA contributions and distributions to underweight assets to reduce drift without selling. This becomes less effective as the portfolio grows relative to contributions.*

---

## 5. 实证模拟对比
## Empirical Simulation Comparison

> **模拟数据，非实盘回测。本节所有数字和图表均由假设数据生成，不代表任何真实市场或投资产品的历史或未来表现。**
> **Simulated data, not a live backtest. All figures and charts in this section are hypothetical.**

### 参数与假设
### Parameters and Assumptions

- 初始资金 **CAD $100,000**，目标配置 **60% 股票指数（Equity Index）+ 40% 债券指数（Bond Index）**；四种策略使用同一条模拟路径。
- 期限 **15 年**，每年 252 个模拟交易日；固定随机种子 **42**。日对数收益由相关正态分布生成。
- 主路径在每个阶段内将随机扰动标准化（均值为 0、标准差为 1），使各阶段的累计对数收益符合预设参数。这是为了构造可解释的示例路径，会低估真实路径的不确定性。
- 无新增资金、无提款。所有收益视为累积在价格中的总回报，不单独模拟分红、利息及其当期税款；忽略管理费、汇率和通胀。
- 每次再平衡恢复至 60/40。年度策略在第 1–14 年末执行；阈值策略每个模拟交易日检查，偏离达到或超过 5 或 10 个百分点即执行（其中 5% 仅作为对比基准）。最后一天不再平衡。
- 交易成本：买入和卖出各 **0.05%（5 bp）**，直接从组合中扣除。初始建仓不计交易成本。
- 交易计数：每次再平衡 = **1 笔卖出 + 1 笔买入**；不计初始建仓和期末清算。
- 税务：非注册账户按平均 ACB 计算已实现资本利得；每年合并盈亏，净亏损向后结转。税率 = **50% × 43.41% = 21.705%**，其中 43.41% 是假设的安大略省边际税率，并非特定个人税率。
- 假设税款由组合以外的资金支付，因此主表收益、波动率和回撤均为**扣除交易成本后、税前**。另列“期末净值减去期间税款”作为简单税后比较，未计税款支付的时间价值。
- TFSA 和 RRSP 内再平衡的当期资本利得税均为 **$0**；RRSP 提款时的所得税未计入。
- 模拟未处理表面亏损规则、亏损向前结转，以及其他账户的交易。

| 模拟阶段 | 股票年化对数漂移 | 股票年化波动率 | 债券年化对数漂移 | 债券年化波动率 | 相关系数 |
|---|---:|---:|---:|---:|---:|
| 第 0–3 年：上涨 | 12% | 15% | 3.0% | 5% | -0.10 |
| 第 3–4 年：股市下跌 | -32% | 28% | 5.0% | 7% | -0.35 |
| 第 4–6 年：恢复 | 15% | 18% | 2.5% | 5% | -0.10 |
| 第 6–7 年：通胀，股债同跌 | -18% | 22% | -10.0% | 9% | 0.45 |
| 第 7–10 年：上涨 | 12% | 16% | 3.5% | 5% | 0.10 |
| 第 10–10.5 年：短期下跌 | -40% | 28% | 4.0% | 7% | -0.30 |
| 第 10.5–15 年：常态增长 | 9% | 16% | 3.5% | 5% | 0.00 |

### 对比结果（模拟数据，非实盘回测）
### Results — Simulated Data, Not a Live Backtest

| 指标 | (a) 无再平衡 | (b) 年度再平衡 | (c) 5% 阈值 | (d) 10% 阈值 |
|---|---:|---:|---:|---:|
| 总回报 Total return | 81.94% | 92.35% | 87.70% | 83.86% |
| 年化回报 CAGR | 4.07% | 4.46% | 4.29% | 4.14% |
| 年化波动率 Annualized volatility | 11.91% | 11.12% | 11.06% | 11.67% |
| 最大回撤 Max drawdown | -25.66% | -25.14% | -24.91% | -25.66% |
| 再平衡次数 | 0 | 14 | 8 | 1 |
| **再平衡交易笔数（买卖分开计）** | **0** | **28** | **16** | **2** |
| 交易成本 | $0 | $81 | $63 | $19 |
| **非注册账户期间估算税** | **$0** | **$5,515** | **$4,530** | **$2,144** |
| TFSA / RRSP 期间资本利得税 | $0 | $0 | $0 | $0 |
| 期末净值（税前） | $181,938 | $192,354 | $187,700 | $183,856 |
| 期末净值 − 期间估算税 | $181,938 | $186,839 | $183,170 | $181,712 |
| 期末全部卖出的额外估算税 | $17,765 | $14,510 | $14,485 | $16,037 |
| 期末清算后净值（扣除全部估算税及清算费用） | $164,082 | $172,233 | $168,591 | $165,583 |
| 期末股票权重 | 68.09% | 56.59% | 57.81% | 57.54% |
| 股票权重平均绝对偏离 | 5.07 pp | 2.36 pp | 1.70 pp | 3.45 pp |

金额均为加元，四舍五入至整数。无再平衡期间不缴税，只是递延了税款；期末清算后仍会产生资本利得税。

### 图表（模拟数据，非实盘回测）
### Charts — Simulated Data, Not a Live Backtest

![净值曲线对比——模拟数据，非实盘回测](assets/rebalancing/equity_curve.png)

![回撤对比——模拟数据，非实盘回测](assets/rebalancing/drawdown.png)

![交易次数与估算税负对比——模拟数据，非实盘回测](assets/rebalancing/trades_and_tax.png)

### 补充检查：另外 100 条模拟路径（模拟数据，非实盘回测）
### Additional 100 Simulated Paths — Simulated Data, Not a Live Backtest

使用相同阶段参数和种子 1000–1099，但**不对随机扰动做标准化**。下表为各指标分别计算的中位数，因此不同列的中位数不一定来自同一条路径。

| 策略 | 总回报中位数 | 年化波动率中位数 | 最大回撤中位数 | 交易笔数中位数 | 期间估算税中位数 |
|---|---:|---:|---:|---:|---:|
| 无再平衡 | 93.20% | 12.01% | -35.05% | 0 | $0 |
| 年度再平衡 | 106.56% | 11.01% | -30.97% | 28 | $4,933 |
| 5% 阈值 | 101.28% | 11.08% | -31.49% | 26 | $5,417 |
| 10% 阈值 | 101.16% | 11.20% | -31.46% | 6 | $3,509 |

### 结果解读
### Interpretation

- **模拟数据，非实盘回测**：在主路径中，年度再平衡的总回报最高（92.35%），清算后净值也最高（$172,233），但交易笔数（28）和期间税款（$5,515）同样最高。
- **5% 阈值**对权重的控制最紧（平均绝对偏离 1.70 个百分点），主路径波动率和最大回撤也最低，交易笔数为年度策略的约 57%。
- **10% 阈值**只再平衡 1 次，期间税款最低（不含无再平衡），但允许更大的权重偏离。扣除期间税款后，其期末净值 $181,712 略低于无再平衡的 $181,938；若计入期末清算，则略高于无再平衡。
- **无再平衡**没有交易和当期税款，但期末股票权重升至 68.09%，风险暴露偏离了原定目标。
- 结论取决于模拟路径：持续单边上涨时，无再平衡可能获得更高收益；下跌过程中持续买入股票，也可能扩大回撤。再平衡应首先被视为**风险控制**工具。实际执行采用第 1 节的统一阈值规则，每季度检查，并优先用现金流调整。

复现脚本：[rebalancing_simulation.py](rebalancing_simulation.py)（需要 numpy、pandas、matplotlib；在仓库根目录运行 `python rebalancing_simulation.py`）。

*In this hypothetical main path, annual rebalancing had the highest return, the 5 pp threshold controlled weights most tightly, and the 10 pp threshold traded least among the rebalancing strategies. These results are simulated and path-dependent.*

---

## 6. 风险
## Risks

- **过度交易与交易成本（Over-trading / transaction costs）**：阈值过窄或检查过于频繁，会增加佣金、买卖价差和换汇成本。
- **趋势市场中过早卖出（Selling winners too early）**：持续上涨时不断减持上涨资产，可能明显落后于不调整的组合。
- **税务拖累（Tax drag）**：非注册账户提前实现资本利得，会减少可继续复利的资金。
- **下跌时的行为犹豫（Behavioral hesitation）**：市场暴跌时，按规则买入下跌资产需要逆着恐惧行动；应在事前写下规则。补仓前仍需确认原有投资理由是否成立。
- **资产同时下跌（Correlation breakdown）**：通胀或利率冲击下，股票和债券可能一起下跌，再平衡无法消除全部损失。
- **模型局限（Model limitations）**：本文模拟使用预设阶段和正态分布，未涵盖所有极端情况；单一路径的优劣不能直接推广到真实市场。

*Risks include excessive trading costs, trimming winners during persistent trends, tax drag, hesitation during crashes, and simultaneous declines across asset classes.*

---

## 免责声明
## Disclaimer

仅供信息参考，不是投资或税务建议。本金存在亏损风险。
*Informational only. Not investment or tax advice. Principal is at risk.*

---

## 附录：README 拆分前原文
## Appendix: Original README Text Before the Split

> 以下为拆分前 `README.md` 中该章节的原文；与已确定规则不一致之处已在 2026-12-28 总审中改正。
> *Text of this section from `README.md` before the split; passages inconsistent with settled rules were corrected in the 2026-12-28 review.*

## 七、卖出纪律（怎么卖）
## Selling Discipline: When to Sell

卖出不是为了猜顶或择时，只有三个明确触发条件：**需要现金时**、**持仓偏离资产配置目标比例时**，以及**投资论点被破坏时**。
*Selling is never about calling a top or timing the market; it has three clear triggers: **when you need cash**, **when holdings drift off your target asset allocation**, and **when the investment thesis breaks**.*

- **偏离再平衡（Threshold rebalancing）**：按第 1 节的统一阈值规则，某类资产相对目标权重偏离达到 **10 个绝对百分点**（每日可交易的流动资产）或 **20 个绝对百分点**（私募 / 非流动资产）时触发再平衡，拉回目标权重；优先用新资金和分配补低配资产，现金流不足时才卖出超配部分。
  *Threshold rebalancing: under the unified rule in Section 1, rebalance when an asset class drifts **10 absolute percentage points** (liquid, daily-tradable assets) or **20 absolute percentage points** (private / illiquid assets) from its target weight. Top up underweight assets with new cash and distributions first, and trim overweight holdings only when cash flow is not enough.*
- **定期检查（Quarterly review，默认）**：默认**每季度检查一次**，达到上述阈值时才再平衡，未达阈值时不交易，省去日常盯盘、减少主观干扰。
  *Quarterly review (default): check **once a quarter** and rebalance only when the thresholds above are reached; no trade is needed otherwise. This avoids constant monitoring and keeps emotions out.*
- **论点被破坏时（When the thesis breaks）**：如果某项资产的投资论点被破坏，立即卖出，不等它回到买入成本。
  *When the thesis breaks: if an asset's investment thesis breaks, sell immediately rather than waiting for it to return to the purchase price.*
- **需要现金时的顺序（Order when raising cash）**：先从**短期政府债券（short-term government bonds）**取钱应急，避免在市场低点被迫急卖风险资产；之后再慢慢通过**反向 DCA（reverse DCA）**，按再平衡原则分批卖出超配（overweight / off-target）过多的资产，既补回安全垫，又顺势恢复目标配置。
  *Order when raising cash: draw from **short-term government bonds** first so you never have to fire-sell risk assets in a downturn; then gradually trim the most overweight / off-target holdings via **reverse DCA** to replenish your buffer and restore target weights.*

---

> 信息整理，不是买卖建议。
> *Information summary, not buy/sell advice.*

[返回章节摘要](sections/selling-discipline.md) · [返回 README](README.md)
