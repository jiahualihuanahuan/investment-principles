# 税务意识再平衡：执行逻辑
# Tax-Aware Rebalancing: Execution Logic

> 草稿，待审阅。本文整理 Jenny 的**个人再平衡方法（Personal Rebalancing Method）**在税务上的执行逻辑：何时触发、卖出顺序、跨账户分流，以及 TFSA 频繁交易风险。触发阈值、复核周期与现金流优先顺序沿用 [投资组合再平衡](rebalancing.md) 中已确定的规则；其余未确认的执行参数标 **TBD**。
> *Draft for review. This note summarizes the tax-aware execution logic of Jenny's **Personal Rebalancing Method**: when to trigger, sell order, cross-account routing, and the TFSA frequent-trading risk. Trigger thresholds, the review cycle, and the cash-flow priority follow the rules already set in [Portfolio Rebalancing](rebalancing.md); other unconfirmed execution parameters are marked **TBD**.*

---

## 1. 再平衡触发规则
## Rebalancing Triggers

触发规则以 [rebalancing.md](rebalancing.md) 为准，本文不另设阈值：

- **阈值触发（Threshold-based）**：按**绝对百分点偏离**（实际权重 − 目标权重）衡量，达到以下阈值时恢复目标权重：
  - **日常可交易的流动资产（Liquid / daily tradable assets）**：偏离目标 **10 个绝对百分点**。
  - **私募 / 非流动资产（Private / illiquid assets）**：偏离目标 **20 个绝对百分点**。
  - *Drift is measured in absolute percentage points. Rebalance liquid, daily-tradable assets when drift from target reaches 10 absolute percentage points, and private or illiquid assets when drift reaches 20 absolute percentage points. See [rebalancing.md](rebalancing.md).*

- **定期触发（Calendar / Periodic）**：默认**每季度复核一次**；采用混合方式时，每季度检查，达到上述统一阈值时再平衡。未达阈值时可不交易。
  - *Default: review quarterly. Under the hybrid default, check quarterly and rebalance when the thresholds above are reached; no trade is required if the thresholds are not met.*

- **现金流入触发（Cash-inflow / Cash-flow rebalancing）**：**优先用现金流调整**。新注入资金、分红或派息优先买入低配资产，尽量在不卖出、不触发资本利得的前提下缩小偏离。
  - 当组合规模远大于新增资金，或市场急跌急涨时，仅靠现金流可能不足以恢复目标；此时达到统一阈值即卖出调整（见 [rebalancing.md](rebalancing.md) 第 4 节）。
  - 注意：非注册账户中的分红和利息即使再投资，通常仍需当期纳税。
  - *Use cash flows first. Direct new contributions and distributions to underweight assets to reduce drift without selling. If cash flow is insufficient, sell to adjust once the thresholds are reached. In non-registered accounts, distributions are generally taxable even when reinvested.*

---

## 2. 赎回与卖出顺序
## Redemption & Sell Order

需要卖出时，先考虑在哪里卖，再考虑卖什么：

1. **先在注册账户内调整（TFSA / RRSP）**：账户内买卖一般不产生当期资本利得税。TFSA 内的亏损不能抵扣其他资本利得；RRSP 提款一般按收入征税，且通常不恢复额度，因此再平衡尽量在账户内完成，不为再平衡而提款。
2. **非注册账户优先税务损耗收割（Tax-Loss Harvesting）**：优先卖出处于亏损的仓位，用已实现资本亏损抵消当年、前 3 年或以后年度的资本利得。
   - **表面亏损规则（Superficial loss rule）**：本人或关联人士（如配偶，以及本人的 TFSA、RRSP、FHSA 等）在亏损卖出**前 30 天至后 30 天**（含卖出日共 61 天）内买入相同或等同资产，且在该期间结束时仍持有，该亏损当期不能抵扣。在非注册账户买回时，被拒亏损通常加入替代资产的 ACB；在 TFSA 或 RRSP 买回时，亏损通常永久无法抵扣。DRIP 和定投也可能触发。
3. **其次考虑 ROC（Return of Capital，资本返还）类资产与现金流**：ROC 分配本身不在收到当年计税，而是降低 ACB，相当于延后到卖出时才体现。需要现金时，可优先使用 ROC 类分配产生的现金流，而不是卖出增值仓位。
   - 注意：卖出 ROC 类资产本身仍可能实现资本利得；ACB 降至零以下时，超出部分一般当年即视为资本利得。
4. **避免卖出短期持有且高浮盈的仓位**：尽量延后实现资本利得，降低非注册账户的税务拖累。加拿大没有美国式的短期 / 长期资本利得税率差，但过早卖出仍会提前锁定税负；极端频繁的短线买卖还可能使 CRA 将收益认定为营业收入（business income），按全额计税。
5. **其余卖出**：在超配资产中选择浮盈较小的仓位，或只调回允许区间的边界（partial rebalancing），减少卖出金额。

- 各步骤之间的排序权重、最小交易金额与部分再平衡边界：**TBD**。

*When selling is required: (1) adjust inside TFSA/RRSP first, where trades generally create no current capital gains tax, and avoid RRSP withdrawals; (2) in non-registered accounts, harvest losses first, watching the superficial loss rule (same or identical property acquired by you or an affiliated person, including your spouse and your TFSA/RRSP/FHSA, from 30 days before to 30 days after the sale and still held at the end of that period); (3) use ROC distributions for cash needs instead of selling appreciated holdings, noting that selling ROC assets can still realize gains and that ACB below zero is generally a capital gain; (4) avoid selling recently bought, highly appreciated positions; (5) otherwise sell lower-gain lots in overweight assets or rebalance only to the band edge. Ordering weights, minimum trade size, and band edges: **TBD**.*

---

## 3. 跨账户执行策略
## Cross-Account Execution

按所有账户合计的权重管理组合；新现金按账户税务特性分流：

| 资产类型 | 优先账户 | 原因 |
|---|---|---|
| **高增长资产**（High-growth equities / ETFs） | **TFSA** | 长期增长与提款一般免税，复利不受税拖累 |
| **利息类资产、美股及美上市 ETF**（Interest-bearing / US-listed equity ETFs） | **RRSP** | 利息按普通收入征税，放入 RRSP 可递延；美加税收协定下，RRSP 直接持有的美股 / 美上市 ETF 的美国股息预扣税（通常 15%）一般可豁免，TFSA 中则不可 |
| **加拿大合资格分红资产**（Canadian eligible dividend ETFs；按 Jenny 偏好优先 ETF 而非个股） | **非注册账户** | 可享受加拿大股息税收抵免（dividend tax credit），对低中税阶较友好 |

- 同一资产在不同账户的落位冲突（例如高增长的美上市 ETF 同时适合 TFSA 与 RRSP）如何取舍：**TBD**。

**TFSA / RRSP 额度用尽后的溢出策略（Overflow Strategy）**

- 年度 TFSA / RRSP 额度用满后，新增资金可考虑：
  - **FHSA**：仅在符合首次购房资格时；
  - **RESP**：仅在有子女教育储蓄需求时，可配合 CESG 等政府补贴；
  - **非注册账户**。
- 在非注册账户中优先配置税务效率较高的资产，例如低周转的宽基 ETF、加拿大合资格股息 ETF 或 ROC 类 ETF。
- 溢出顺序与各账户权重：**TBD**。各账户额度与规则以 CRA 现行规定为准。

*Manage weights across all accounts combined. Route new cash by account tax treatment: high-growth assets to TFSA; interest-bearing assets and US-listed equity ETFs to RRSP (treaty exemption from the usual 15% U.S. dividend withholding on direct US holdings); Canadian eligible dividend ETFs to non-registered accounts (dividend tax credit). After TFSA/RRSP room is used up, overflow may go to FHSA (if eligible), RESP (if saving for a child's education), and non-registered accounts, favouring tax-efficient holdings there. Overflow order and weights: **TBD**.*

---

## 4. TFSA 日内交易陷阱警示
## TFSA Day-Trading & Frequent Trading Trap

- **风险**：TFSA 内的合格投资收益一般免税，但如果 CRA 认定 TFSA 信托在“经营业务”（carrying on a business），该业务收入须在 TFSA 内缴纳所得税（《所得税法》第 146.2(6) 条），即按营业收入全额计税，而不是资本利得的 50% 计入；未按时缴税还可能产生利息。具体罚金视个案而定。
- **判断因素**：CRA 已归档的解释公告 IT-479R 第 11 段列出的常见因素包括：交易频率、持有期长短、以转售获利为目的买入的意图、证券的性质与数量、研究市场所花时间、是否使用融资 / 保证金 / 借款、是否具备专业知识。第 12 段说明单一因素不一定足以定性。法院在 TFSA 日内交易案件中也采用了这类因素。
- **长期持有 vs 主动交易**：CRA 没有公布单一的交易次数或持有期红线，属于逐案判断（case-by-case）。
- **实操红线**：TFSA 仅用于长期持有与低频再平衡，避免日内交易（day trading）和高频换手。个人再平衡方法在 TFSA 内的最大换手频率或最短持有期：**TBD**。

*If CRA finds that a TFSA trust is carrying on a business, the business income is taxable inside the TFSA (Income Tax Act s. 146.2(6)) and fully included, unlike capital gains at a 50% inclusion rate; unpaid tax may also accrue interest. Common factors (archived IT-479R, para. 11): frequency of transactions, duration of holdings, intention to resell at a profit, nature and quantity of securities, time spent studying markets, financing or borrowed funds, and specialized knowledge; no single factor is necessarily decisive (para. 12). There is no published trade-count or holding-period safe line: case-by-case. Practical rule: use the TFSA for long-term holding and low-frequency rebalancing only. Personal rebalancing limits for TFSA turnover: **TBD**.*

参考 / References：[CRA T4037 Capital Gains](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4037.html)、[CRA IT-479R (archived)](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/it479r.html)、[Income Tax Act s. 146.2](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-146.2.html)。税务规则可能变化，执行前请核对 CRA 最新规定。

---

## 5. 说明
## Notes

- 触发阈值、复核周期和现金流优先顺序采用 [rebalancing.md](rebalancing.md) 中已确定的规则。卖出排序权重、最小交易金额、部分再平衡边界、跨账户冲突取舍、溢出顺序与权重，以及 TFSA 换手上限尚未确认，标 **TBD**，不作编造。
- 本文不包含个人持仓或配置比例。

*Trigger thresholds, the review cycle, and the cash-flow priority follow the rules already set in [rebalancing.md](rebalancing.md). Sell-ordering weights, minimum trade size, partial-rebalancing band edges, cross-account conflict tie-breakers, overflow order and weights, and the TFSA turnover cap are unconfirmed and marked **TBD**; they are not invented.*

> 信息整理，不是买卖建议。
> *Information summary, not buy/sell advice.*

[返回 README](README.md)
