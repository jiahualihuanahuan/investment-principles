# CFA 课程差距分析：个人投资者视角
# CFA Curriculum Gap Analysis: An Individual Investor's View

> 草稿，待审阅。本文对照 CFA Institute 课程 Level I 与 Level II 的 **Portfolio Management**、**Quantitative Methods**、**Ethical and Professional Standards**（仅与个人投资决策相关的部分）以及 **Behavioral Finance**，检查本仓库全部 41 个 Markdown 文件（README、12 个核心章节、全部专题），列出仓库**没有覆盖或只是一笔带过**、但对加拿大长期个人投资者实际有用的知识点。对照依据是 CFA Institute 公布的学习成果说明（Learning Outcome Statements）：Level I Portfolio Management（2023 版）、Level I Quantitative Methods 与 Ethical and Professional Standards（2025 版）、Level II Portfolio Management（2024/2025 版）。文中只引用主题模块名称，不引用阅读编号。本文**不做技术分析、不建议择时**（见 [底层信念](sections/core-beliefs.md)）。
> *Draft for review. This note compares the CFA Institute curriculum for Level I and Level II—**Portfolio Management**, **Quantitative Methods**, **Ethical and Professional Standards** (only the parts relevant to personal investment decisions), and **Behavioral Finance**—against all 41 Markdown files in this repository (the README, 12 core sections, and all topic notes). It lists knowledge the repository **does not cover or only mentions in passing** but that is practically useful to a Canadian long-term individual investor. The comparison uses the Learning Outcome Statements published by CFA Institute: Level I Portfolio Management (2023), Level I Quantitative Methods and Ethical and Professional Standards (2025), and Level II Portfolio Management (2024/2025). Only topic module names are cited, not reading numbers. This note uses **no technical analysis and recommends no market timing** (see [Core Beliefs](sections/core-beliefs.md)).*

---

> **活文档（Living document，2026-12-28 起）**：本清单持续维护。每补完一项缺失（例如新建 `longevity-risk.md` 或扩充 `behavioral-finance.md`），就在下方对应条目标题上用删除线划掉，并注明补在哪个文件、哪个 commit，格式：`~~标题~~ — 已补：[文件](文件.md)，commit \`abc1234\``。当前 10 项优先缺失全部保留，等后续章节陆续补齐。
> *Living document (since 2026-12-28): this list is maintained over time. Each time a gap is filled (for example a new `longevity-risk.md` or an expanded `behavioral-finance.md`), strike through the matching item heading below and note the file and commit that filled it, in the form `~~Title~~ — Filled: [file](file.md), commit \`abc1234\``. All 10 current priority gaps stay on the list until later notes fill them.*

## 一、现有覆盖清单
## Coverage Inventory

| 主题 Topic | 文件 Files | 覆盖程度 Coverage |
|---|---|---|
| 为什么投资、通胀侵蚀购买力 / Why invest; inflation erodes purchasing power | [sections/why-invest.md](sections/why-invest.md)、[great-meltup-thesis.md](great-meltup-thesis.md)、[sections/core-beliefs.md](sections/core-beliefs.md) | 已覆盖 / Covered |
| 投资前的地基：储蓄、高息债、3–6 个月应急金 / Foundation: saving, high-interest debt, 3–6 month emergency fund | [sections/before-you-invest.md](sections/before-you-invest.md)、[sections/quick-start.md](sections/quick-start.md) | 已覆盖 / Covered |
| 投资政策声明（IPS）：目标、风险能力与意愿、约束、流动性、税务、治理 / IPS: objectives, ability vs willingness, constraints, liquidity, tax, governance | [investment-policy-statement.md](investment-policy-statement.md) | 已覆盖 / Covered |
| 资产配置、核心-卫星、分散、低费率 / Asset allocation, core-satellite, diversification, low fees | [asset-allocation.md](asset-allocation.md)、[sections/asset-allocation.md](sections/asset-allocation.md)、[why-these-asset-classes.md](why-these-asset-classes.md) | 已覆盖 / Covered |
| 风险分档、风险收益权衡、蒙特卡洛示例 / Risk tiers, risk-return trade-off, Monte Carlo example | [asset-allocation-tiers.md](asset-allocation-tiers.md) | 已覆盖（模拟方法的局限只略提）/ Covered (simulation limits only briefly) |
| 均值-方差、有效前沿、夏普比率、年度回顾 / Mean-variance, efficient frontier, Sharpe ratio, annual review | [annual-review.md](annual-review.md)、[capm.md](capm.md)、[black-litterman.md](black-litterman.md) | 已覆盖 / Covered |
| CAPM、系统性与非系统性风险、beta / CAPM, systematic vs nonsystematic risk, beta | [capm.md](capm.md) | 已覆盖 / Covered |
| 多因子模型 / Multifactor models | [factor-investing.md](factor-investing.md) | 已覆盖 / Covered |
| 各类资产的主要风险、久期、利率风险、再投资风险 / Risks by asset class, duration, interest-rate and reinvestment risk | [understanding-risk.md](understanding-risk.md)、[sections/understanding-risk.md](sections/understanding-risk.md) | 已覆盖 / Covered |
| 尾部风险、肥尾、危机中相关性上升 / Tail risk, fat tails, correlation spikes in crises | [tail-risk.md](tail-risk.md) | 已覆盖 / Covered |
| 行为偏差（5 种）与纪律 / Behavioral biases (five) and discipline | [behavioral-finance.md](behavioral-finance.md)、[sections/bear-market-mindset.md](sections/bear-market-mindset.md)、[sections/investor-mindset.md](sections/investor-mindset.md) | 部分覆盖 / Partial |
| 买入、卖出、再平衡规则 / Buying, selling, rebalancing rules | [sections/buying-discipline.md](sections/buying-discipline.md)、[sections/selling-discipline.md](sections/selling-discipline.md)、[rebalancing.md](rebalancing.md) | 已覆盖 / Covered |
| 现金管理 / Cash management | [cash-management.md](cash-management.md)、[sections/cash-management.md](sections/cash-management.md) | 已覆盖 / Covered |
| 收入型策略 / Income-oriented strategy | [income-oriented-strategy.md](income-oriented-strategy.md)、[sections/income-strategy.md](sections/income-strategy.md) | 已覆盖 / Covered |
| 黄金、白银、商品现货与生产商 / Gold, silver, commodity spot vs producers | [gold-thesis.md](gold-thesis.md)、[silver-thesis.md](silver-thesis.md)、[commodities-allocation.md](commodities-allocation.md) | 已覆盖 / Covered |
| 加拿大账户与税务、资产定位 / Canadian accounts and tax, asset location | [canadian-account-tax-structure.md](canadian-account-tax-structure.md)、[tax-aware-rebalancing.md](tax-aware-rebalancing.md) | 已覆盖 / Covered |
| 工薪与自雇个人所得税 / Personal and self-employment tax | [personal-and-self-employment-tax.md](personal-and-self-employment-tax.md) | 已覆盖 / Covered |
| 退休提取顺序、RRIF、OAS/GIS / Retirement withdrawal order, RRIF, OAS/GIS | [retirement-withdrawal-sequence.md](retirement-withdrawal-sequence.md) | 已覆盖 / Covered |
| 回报顺序风险、名义与实际回报 / Sequence-of-returns risk, nominal vs real return | [sequence-of-returns-risk.md](sequence-of-returns-risk.md)、[annual-review.md](annual-review.md) | 已覆盖 / Covered |
| 汇率风险、对冲与不对冲 ETF、换汇成本 / Currency risk, hedged vs unhedged ETFs, conversion costs | [currency-risk.md](currency-risk.md) | 已覆盖（对冲工具原理只一句）/ Covered (hedging mechanics in one sentence) |
| 遗产、受益人、人寿保险作为遗产流动性 / Estate, beneficiaries, life insurance as estate liquidity | [estate-beneficiary.md](estate-beneficiary.md)、[estate-planning-canada.md](estate-planning-canada.md) | 已覆盖 / Covered |
| 时间成本、主动经营 vs 被动、持有成本 / Time cost, active ventures vs passive, cost of ownership | [active-ventures-vs-passive.md](active-ventures-vs-passive.md)、[why-these-asset-classes.md](why-these-asset-classes.md)、[cost-of-ownership.md](cost-of-ownership.md) | 已覆盖 / Covered |

---

## 二、候选缺失项逐一核对
## Candidate Gaps Checked One by One

| 候选主题 Candidate | 结论 Verdict | 依据 Evidence |
|---|---|---|
| 行为金融学的具体偏差清单 / Specific behavioral bias checklist | **部分覆盖 / Partial** | [behavioral-finance.md](behavioral-finance.md) 只写了损失厌恶、过度自信、锚定、从众、近因，以及 FOMO 和盯成本价；没有认知错误与情绪偏差的分类，也没有 CFA 列出的其余偏差。/ Only loss aversion, overconfidence, anchoring, herding, recency, plus FOMO and cost-basis focus; no cognitive-vs-emotional classification and none of the other CFA biases. |
| 蒙特卡洛与情景分析的规范用法 / Proper use of Monte Carlo and scenario analysis | **部分覆盖 / Partial** | [asset-allocation-tiers.md](asset-allocation-tiers.md) 有一个多元正态蒙特卡洛示例，并说明结果取决于输入；[investment-policy-statement.md](investment-policy-statement.md) 列出压力测试情景（幅度 TBD）。没有讲模拟方法的选择、局限和历史情景分析。/ One multivariate-normal Monte Carlo example that notes input dependence; the IPS lists stress scenarios (magnitudes TBD). No discussion of method choice, limitations, or historical scenario analysis. |
| 流动性风险管理 / Liquidity risk management | **基本覆盖 / Largely covered** | 3–6 个月应急金、退休 2–3 年现金垫、非流动资产 20 个百分点阈值、IPS 流动性一节、直接房产流动性差。缺的是“市场流动性 vs 资金流动性”的区分，优先级低。/ Emergency fund, 2–3 year retirement cash buffer, 20 pp threshold for illiquid assets, IPS liquidity section, poor liquidity of direct property. Missing only the market-vs-funding liquidity distinction; low priority. |
| 汇率对冲工具（远期、期货、对冲 ETF）/ FX hedging tools (forwards, futures, hedged ETFs) | **基本覆盖 / Largely covered** | [currency-risk.md](currency-risk.md) 已比较对冲与不对冲 ETF，提到对冲通过滚动远期完成及其成本，并定下 50/50 框架。只缺对冲成本为何约等于两国利差的简短解释。/ Compares hedged and unhedged ETFs, notes hedging is done with rolling forwards and its cost, and sets the 50/50 framework. Only a short explanation of why hedge cost roughly equals the interest-rate differential is missing. |
| 道德与利益冲突（个人投资者视角）/ Ethics and conflicts of interest (individual's view) | **缺失 / Missing** | 全库没有讨论顾问或产品销售的利益冲突、收费方式、适当性（KYC）或营销表述。/ No discussion of advisor or product-seller conflicts, fee structures, suitability (KYC), or marketing claims. |
| 税务递延账户的生命周期管理 / Lifecycle management of tax-deferred accounts | **部分覆盖 / Partial** | 账户规则、资产定位、退休提取顺序、71 岁转 RRIF 都已覆盖；缺的是按人生阶段安排账户：何时优先 TFSA 还是 RRSP、RRSP 扣除的时机、配偶 RRSP、退休前几年的风险安排。/ Account rules, asset location, withdrawal order, and RRIF conversion at 71 are covered; missing is a life-stage plan for accounts: when TFSA vs RRSP first, timing of RRSP deductions, spousal RRSP, risk setup in the years before retirement. |
| 长寿风险（顺序风险之外）/ Longevity risk (beyond sequence risk) | **缺失 / Missing** | 全库没有“长寿”或 longevity；年金只作为 RRSP 到期选项或遗产工具出现。/ No mention of longevity; annuities appear only as an RRSP maturity option or an estate tool. |
| 名义 vs 实际回报 / Nominal vs real returns | **已覆盖 / Covered** | [annual-review.md](annual-review.md) 第五节、[sequence-of-returns-risk.md](sequence-of-returns-risk.md) 第六节、[investment-policy-statement.md](investment-policy-statement.md) 2.1。 |
| 投资政策声明（IPS）/ Investment policy statement | **已覆盖 / Covered** | [investment-policy-statement.md](investment-policy-statement.md)。 |
| 人力资本 / Human capital | **只字未提（仅一处括号）/ Barely mentioned** | 只在 IPS 问卷第 3 题括号里出现“收入（人力资本）”；没有把人力资本当作资产来分析。/ Appears only in parentheses in IPS questionnaire item 3; human capital is not analyzed as an asset. |
| 资金加权 vs 时间加权回报 / Money- vs time-weighted returns | **只字未提 / Barely mentioned** | [annual-review.md](annual-review.md) 只把“用时间加权还是资金加权”标为 TBD，没有解释两者区别。/ Only marks the choice as TBD, without explaining the difference. |
| 费率 / MER 拖累 / Fees and MER drag | **部分覆盖 / Partial** | [asset-allocation.md](asset-allocation.md) 说明 MER 是“负复利”，但没有量化长期拖累，也没有讲产品总成本（MER 之外的交易成本、跟踪差异）。/ Says MER is negative compounding, but does not quantify long-term drag or cover total cost of ownership of a fund (trading costs, tracking difference beyond MER). |
| 回测偏差 / Backtesting biases | **部分覆盖 / Partial** | [commodities-allocation.md](commodities-allocation.md) 提到滞后数据“避免未来函数”，[rebalancing.md](rebalancing.md) 说明模拟不是实盘回测；没有系统讲生存偏差、前视偏差、数据挖掘偏差。/ Mentions lagging data to avoid look-ahead and that a simulation is not a live backtest; no systematic treatment of survivorship, look-ahead, or data-mining bias. |

---

## 三、优先缺失项（Top 10）
## Top 10 Priority Gaps

### 1. 行为偏差完整清单：认知错误与情绪偏差
### Full Behavioral Bias Checklist: Cognitive Errors and Emotional Biases

- **为什么 CFA 认为重要**：Level I 模块 *The Behavioral Biases of Individuals* 把偏差分为认知错误（信念坚持类：保守主义、确认偏误、代表性、控制幻觉、后见之明；信息处理类：锚定与调整、心理账户、框架效应、可得性）和情绪偏差（损失厌恶、过度自信、自我控制、现状偏差、禀赋效应、后悔厌恶）。CFA 指出认知错误较容易通过信息和规则纠正，情绪偏差更难纠正，往往只能适应。
  *Why CFA considers it important: the Level I module The Behavioral Biases of Individuals splits biases into cognitive errors (belief perseverance: conservatism, confirmation, representativeness, illusion of control, hindsight; information processing: anchoring and adjustment, mental accounting, framing, availability) and emotional biases (loss aversion, overconfidence, self-control, status quo, endowment, regret aversion). CFA notes cognitive errors are easier to correct with information and rules, while emotional biases are harder and often must be accommodated.*
- **对 Jenny 的用处**：心理账户（把钱分成“本金”和“收益”）、现状偏差（该再平衡时不动）和后悔厌恶（怕卖错）会直接影响再平衡和卖出纪律的执行。
  *Use for Jenny: mental accounting (splitting money into "principal" and "gains"), status quo bias (not acting when rebalancing is due), and regret aversion (fear of selling wrongly) directly affect whether rebalancing and selling rules are followed.*
- **建议位置**：扩充 [behavioral-finance.md](behavioral-finance.md)，加一张偏差清单表，每种偏差写一句表现和对应的现有规则。
  *Suggested placement: expand behavioral-finance.md with a bias table, one line per bias on how it shows up and which existing rule counters it.*

### 2. 长寿风险
### Longevity Risk

- **为什么 CFA 认为重要**：CFA 的组合规划把投资期限列为约束条件，而个人的真实期限取决于寿命，事先无法确定：活得比预期久，退休储蓄可能在去世前用完。它和回报顺序风险不同：顺序风险讲下跌发生的时间，长寿风险讲钱要支撑多少年。
  *Why CFA considers it important: CFA's portfolio planning lists the investment horizon as a constraint, and an individual's true horizon depends on lifespan, which is unknown in advance: living longer than expected can exhaust retirement savings before death. It differs from sequence risk: sequence risk is about when losses occur; longevity risk is about how many years the money must last.*
- **对 Jenny 的用处**：CPP、OAS 是终身收入，本身就是长寿对冲；RRIF 最低提取、年金选项和退休提款率都与它有关。仓库目前完全没有讨论。
  *Use for Jenny: CPP and OAS are lifetime income and act as longevity hedges; RRIF minimum withdrawals, annuity options, and the retirement withdrawal rate all relate to it. The repository does not discuss it at all.*
- **建议位置**：新建 `longevity-risk.md`，与 [sequence-of-returns-risk.md](sequence-of-returns-risk.md) 和 [retirement-withdrawal-sequence.md](retirement-withdrawal-sequence.md) 互链。规划寿命、提款率等个人参数标 TBD。
  *Suggested placement: new longevity-risk.md, cross-linked with sequence-of-returns-risk.md and retirement-withdrawal-sequence.md. Personal parameters such as planning age and withdrawal rate marked TBD.*

### 3. 人力资本与保险
### Human Capital and Insurance

- **为什么 CFA 认为重要**：CFA 把个人的总财富看成金融资本加人力资本（未来劳动收入的现值）。人力资本的规模、稳定性和与股市的相关性，决定了一个人能承担多少投资风险；伤残、重病、早逝或失业会直接损害人力资本，所以保险是风险管理的一部分。Level I 模块 *Introduction to Risk Management* 要求识别金融与非金融风险来源及其相互作用。
  *Why CFA considers it important: CFA views an individual's total wealth as financial capital plus human capital (the present value of future labor income). The size, stability, and stock-market correlation of human capital determine how much investment risk a person can bear; disability, critical illness, premature death, or job loss directly damage human capital, so insurance is part of risk management. The Level I module Introduction to Risk Management asks candidates to identify financial and non-financial sources of risk and how they interact.*
- **对 Jenny 的用处**：自雇收入波动更大（见个人所得税笔记），人力资本风险也不同；仓库只在 IPS 问卷里把收入稳定性当作一个打分项，没有讨论保险（人寿保险只在遗产笔记中作为遗产流动性工具出现）。
  *Use for Jenny: self-employment income is more variable (see the personal tax note), so human-capital risk differs; the repository treats income stability only as an IPS questionnaire score and does not discuss insurance (life insurance appears only in the estate notes as an estate-liquidity tool).*
- **建议位置**：新建 `human-capital-and-insurance.md`，或在 [investment-policy-statement.md](investment-policy-statement.md) 2.2 风险容忍度下补一小节。
  *Suggested placement: new human-capital-and-insurance.md, or a subsection under 2.2 Risk Tolerance in investment-policy-statement.md.*

### 4. 利益冲突、费用披露与适当性（个人投资者视角的道德）
### Conflicts of Interest, Fee Disclosure, and Suitability (Ethics from the Individual's View)

- **为什么 CFA 认为重要**：Level I *Ethical and Professional Standards* 要求投资专业人士把客户利益放在自身利益之前、披露利益冲突、公平对待客户并只做适合客户的推荐。对个人投资者来说，这转化为几个实际问题：顾问或销售人员靠什么赚钱（佣金、trailing 费用、产品内嵌费用）、推荐是否适合自己的目标和风险承受度、营销材料是否夸大收益或淡化风险。
  *Why CFA considers it important: Level I Ethical and Professional Standards requires investment professionals to put client interests before their own, disclose conflicts of interest, deal fairly with clients, and make only suitable recommendations. For an individual investor this becomes practical questions: how the advisor or seller is paid (commissions, trailing fees, embedded product fees), whether a recommendation fits one's objectives and risk tolerance, and whether marketing overstates returns or downplays risk.*
- **对 Jenny 的用处**：收入型、备兑看涨、带杠杆的 ETF 常以“高分配率”营销，而分配率不等于总回报（仓库已指出这一点）；知道如何识别利益冲突和营销话术，有助于坚持低费率、透明的产品。
  *Use for Jenny: income, covered-call, and leveraged ETFs are often marketed on a "high distribution rate", which is not the same as total return (the repository already notes this); knowing how to spot conflicts and marketing language supports staying with low-cost, transparent products.*
- **建议位置**：新建 `advisor-conflicts-and-product-due-diligence.md`。不涉及 GIPS 或职业操守执行程序。
  *Suggested placement: new advisor-conflicts-and-product-due-diligence.md. Excludes GIPS and professional enforcement procedures.*

### 5. 资金加权回报与时间加权回报
### Money-Weighted vs Time-Weighted Returns

- **为什么 CFA 认为重要**：Level I 模块 *Rates and Returns* 和 *Portfolio Risk and Return: Part I* 要求比较资金加权回报（类似内部收益率，受存取款时间和金额影响）与时间加权回报（剔除现金流影响，衡量投资本身的表现）。两者回答的问题不同：时间加权适合和指数比较，资金加权反映投资者实际赚到的回报。
  *Why CFA considers it important: the Level I modules Rates and Returns and Portfolio Risk and Return: Part I ask candidates to compare the money-weighted return (like an internal rate of return, affected by the timing and size of deposits and withdrawals) with the time-weighted return (which removes cash-flow effects and measures the investments themselves). They answer different questions: time-weighted suits comparison with an index; money-weighted reflects what the investor actually earned.*
- **对 Jenny 的用处**：年度回顾要把组合回报与指数对比，而定投意味着年内不断有新资金进入；选错口径会让对比失真。[annual-review.md](annual-review.md) 目前把这个选择标为 TBD。
  *Use for Jenny: the annual review compares portfolio return with indexes, and DCA means new money enters throughout the year; the wrong measure distorts the comparison. annual-review.md currently marks this choice TBD.*
- **建议位置**：在 [annual-review.md](annual-review.md) 第二节补充两者的定义、公式和一个 Python 示例，是否采用仍由 Jenny 决定。
  *Suggested placement: add definitions, formulas, and a Python example to section 2 of annual-review.md; Jenny still decides which to use.*

### 6. 蒙特卡洛与情景分析的规范用法
### Proper Use of Monte Carlo and Scenario Analysis

- **为什么 CFA 认为重要**：Level I 模块 *Simulation Methods* 介绍蒙特卡洛模拟和自助法（bootstrap）重抽样；Level II 模块 *Backtesting and Simulation* 和 *Measuring and Managing Market Risk* 比较蒙特卡洛与历史模拟，并介绍情景分析和敏感性分析。CFA 强调模拟结果取决于分布假设和输入，正态分布会低估极端事件，历史模拟受样本期限制。
  *Why CFA considers it important: the Level I module Simulation Methods introduces Monte Carlo simulation and bootstrap resampling; the Level II modules Backtesting and Simulation and Measuring and Managing Market Risk compare Monte Carlo with historical simulation and introduce scenario and sensitivity analysis. CFA stresses that results depend on distributional assumptions and inputs, that the normal distribution understates extreme events, and that historical simulation is limited by the sample period.*
- **对 Jenny 的用处**：[asset-allocation-tiers.md](asset-allocation-tiers.md) 的模拟假设月回报服从多元正态分布，而 [tail-risk.md](tail-risk.md) 指出真实回报是肥尾的；两者没有互相说明。补上局限、肥尾处理和历史情景（如 2008、2020、2022 股债同跌），能避免把模拟的“较差 10% 回撤”看得过于乐观。情景分析只用于评估风险承受度，不用于择时。
  *Use for Jenny: the simulation in asset-allocation-tiers.md assumes monthly returns are multivariate normal, while tail-risk.md notes real returns have fat tails; the two are not reconciled. Adding limitations, fat-tail treatment, and historical scenarios (such as 2008, 2020, and 2022 when stocks and bonds fell together) avoids reading the simulated "worst-decile drawdown" too optimistically. Scenario analysis is only for assessing risk tolerance, not for timing.*
- **建议位置**：在 [asset-allocation-tiers.md](asset-allocation-tiers.md) 第五节后加“模拟的局限与情景分析”一小节，并链接 [tail-risk.md](tail-risk.md)。
  *Suggested placement: a subsection "Simulation Limitations and Scenario Analysis" after section 5 of asset-allocation-tiers.md, linked to tail-risk.md.*

### 7. 税务递延账户的生命周期管理
### Lifecycle Management of Tax-Deferred Accounts

- **为什么 CFA 认为重要**：CFA 的 IPS 框架把投资期限和税务列为约束条件，并指出个人投资者的目标和约束会随人生阶段变化。账户的税务特性（供款扣除、延税、免税提取）在不同收入阶段价值不同，所以账户选择和资产定位应随生命周期调整。
  *Why CFA considers it important: CFA's IPS framework lists time horizon and tax as constraints, and notes that an individual's objectives and constraints change over life stages. The tax features of accounts (deductible contributions, tax deferral, tax-free withdrawals) are worth different amounts at different income stages, so account choice and asset location should adjust over the lifecycle.*
- **对 Jenny 的用处**：仓库已详细写了各账户规则、资产定位和退休后提取顺序，但没有把它们串成一条时间线：积累期低收入年份 TFSA 与 RRSP 的先后、RRSP 扣除可结转的用法、配偶 RRSP、退休前几年如何安排风险和现金垫、71 岁转 RRIF 前后的衔接。
  *Use for Jenny: the repository details account rules, asset location, and post-retirement withdrawal order, but does not join them into one timeline: TFSA vs RRSP order in low-income accumulation years, carrying forward RRSP deductions, spousal RRSP, arranging risk and cash buffers in the years before retirement, and the transition around RRIF conversion at 71.*
- **建议位置**：在 [canadian-account-tax-structure.md](canadian-account-tax-structure.md) 新增“账户的生命周期”一节，或新建 `account-lifecycle.md`，链接退休提取顺序笔记。先后顺序若 Jenny 未定，标 TBD。
  *Suggested placement: a new "Account Lifecycle" section in canadian-account-tax-structure.md, or new account-lifecycle.md, linked to the withdrawal-sequence note. Any ordering Jenny has not decided is marked TBD.*

### 8. 回测偏差：生存偏差、前视偏差与数据挖掘
### Backtesting Biases: Survivorship, Look-Ahead, and Data Mining

- **为什么 CFA 认为重要**：Level II 模块 *Backtesting and Simulation* 要求识别回测中的问题。常见问题包括生存偏差（只看存活下来的基金或公司，高估历史回报）、前视偏差（使用当时还不可得的数据）和数据挖掘偏差（反复尝试直到找到好看的结果）。这些偏差会让历史结果看起来比实际可获得的更好。
  *Why CFA considers it important: the Level II module Backtesting and Simulation asks candidates to identify problems in a backtest. Common problems include survivorship bias (looking only at funds or companies that survived, overstating historical returns), look-ahead bias (using data not available at the time), and data-mining bias (trying repeatedly until results look good). These biases make historical results look better than what was actually achievable.*
- **对 Jenny 的用处**：仓库有商品静态回测和再平衡模拟；[commodities-allocation.md](commodities-allocation.md) 已注意滞后 CPI 以避免未来函数，但没有说明生存偏差和数据挖掘偏差。写清楚这些偏差，有助于正确解读任何历史数据，也与“不因历史表现切换策略”的原则一致。
  *Use for Jenny: the repository has commodity static backtests and a rebalancing simulation; commodities-allocation.md already lags CPI to avoid look-ahead, but does not explain survivorship or data-mining bias. Stating these biases helps interpret any historical data correctly and fits the principle of not switching strategies based on past performance.*
- **建议位置**：新建 `backtesting-biases.md`，或在 [annual-review.md](annual-review.md) 说明一节加一段，并链接商品和再平衡笔记。
  *Suggested placement: new backtesting-biases.md, or a paragraph in the Notes section of annual-review.md, linked to the commodity and rebalancing notes.*

### 9. 费率拖累与基金总持有成本
### Fee Drag and the Total Cost of Owning a Fund

- **为什么 CFA 认为重要**：Level II 模块 *Exchange-Traded Funds: Mechanics and Applications* 要求描述持有 ETF 的成本，包括管理费、买卖价差、佣金、折溢价和跟踪误差的来源。费用每年从回报中扣除并持续复利，是少数可以事先确定的拖累。
  *Why CFA considers it important: the Level II module Exchange-Traded Funds: Mechanics and Applications asks candidates to describe the costs of owning an ETF, including management fees, bid-ask spreads, commissions, premiums and discounts, and sources of tracking error. Fees are deducted from returns every year and compound, making them one of the few drags known in advance.*
- **对 Jenny 的用处**：仓库多处说“低费率”，但没有量化：例如 0.2% 与 1.0% 的年费率在 20–30 年里会拉开多大差距。收入型或杠杆 ETF 的费率通常更高，量化后更容易比较。
  *Use for Jenny: the repository says "low fees" in several places but never quantifies it: for example, how far 0.2% and 1.0% annual fees diverge over 20–30 years. Income or leveraged ETFs usually charge more, so quantification makes comparison easier.*
- **建议位置**：在 [asset-allocation.md](asset-allocation.md) 的费率一段后补一个 Python 示例，或新建 `fees-and-fund-costs.md`。
  *Suggested placement: a Python example after the fee paragraph in asset-allocation.md, or new fees-and-fund-costs.md.*

### 10. 算术平均、几何平均与波动拖累
### Arithmetic Mean, Geometric Mean, and Volatility Drag

- **为什么 CFA 认为重要**：Level I 模块 *Rates and Returns* 和 *Statistical Measures of Asset Returns* 区分不同的回报度量及其适用场合。算术平均适合描述单期预期回报，几何平均反映多期实际复利增长；波动越大，两者差距越大（波动拖累）。
  *Why CFA considers it important: the Level I modules Rates and Returns and Statistical Measures of Asset Returns distinguish return measures and their appropriate uses. The arithmetic mean suits single-period expected returns, while the geometric mean reflects multi-period compounded growth; the more volatile the returns, the wider the gap (volatility drag).*
- **对 Jenny 的用处**：[asset-allocation-tiers.md](asset-allocation-tiers.md) 用算术预期回报比较各档，[sequence-of-returns-risk.md](sequence-of-returns-risk.md) 在例子里算出了算术和几何平均，但没有解释为什么长期规划应看几何回报。进取档的算术回报较高，几何回报的优势会小一些。
  *Use for Jenny: asset-allocation-tiers.md compares tiers with arithmetic expected returns, and sequence-of-returns-risk.md computes both means in an example, but neither explains why long-term planning should look at geometric returns. Aggressive tiers have higher arithmetic returns, but their geometric advantage is smaller.*
- **建议位置**：在 [asset-allocation-tiers.md](asset-allocation-tiers.md) 第二节加一段说明，并在表格中补一列几何回报（示例）。
  *Suggested placement: a paragraph in section 2 of asset-allocation-tiers.md, plus an illustrative geometric-return column in the table.*

---

## 四、其他缺失或薄弱项（优先级较低）
## Other Missing or Weak Areas (Lower Priority)

| 主题 Topic | 为什么 CFA 认为重要 / 现状 Why CFA considers it important / current state | 建议位置 Placement |
|---|---|---|
| 目标为本的配置与资金分桶 / Goals-based allocation and bucketing | CFA 的个人投资者规划按目标、期限和约束来定配置；不同目标（购房、教育、退休）期限不同，风险也应不同。仓库的 IPS 和分档笔记提到近端大额支出应放低波动资产，但没有按目标分桶的框架。/ CFA plans individual portfolios by goals, horizons, and constraints; goals such as a home, education, and retirement have different horizons and risk. The IPS and tiers notes say near-term large expenses belong in low-volatility assets, but there is no goal-bucketing framework. | [investment-policy-statement.md](investment-policy-statement.md) 2.5 或 [asset-allocation-tiers.md](asset-allocation-tiers.md) |
| 生命周期配置与下滑路径 / Lifecycle allocation and glide paths | 收入型与指数型的比例随年龄、收入和现金流缺口调整，仓库已记录 Jenny 的原则；但没有讨论整体股债比例是否随人生阶段变化，以及目标日期基金的下滑路径是什么。是否采用由 Jenny 决定，不预设。/ The income vs index split by age, income, and cash-flow gap is recorded as Jenny's principle, but the notes do not discuss whether the overall stock-bond mix changes over life stages or what a target-date glide path is. Whether to adopt one is Jenny's decision; nothing is assumed. | [asset-allocation-tiers.md](asset-allocation-tiers.md) |
| 通胀挂钩债券 / Inflation-linked bonds | Level II 模块 *Economics and Investment Markets* 讨论名义债券与通胀挂钩债券的收益率差所反映的通胀预期。实际回报债券（如加拿大 RRB）是直接对冲通胀的工具，仓库未提及。/ The Level II module Economics and Investment Markets discusses the yield gap between nominal and inflation-indexed bonds as an inflation expectation. Real return bonds (such as Canadian RRBs) directly hedge inflation and are not mentioned. | [why-these-asset-classes.md](why-these-asset-classes.md) 第二节债券 |
| 下行风险指标 / Downside risk measures | Level I 模块 *Portfolio Mathematics* 介绍 shortfall risk 和安全第一比率；夏普比率把上涨和下跌波动同等看待。仓库年度回顾只用夏普比率，可承受回撤已在分档和 IPS 中使用，但没有和下行风险指标联系起来。/ The Level I module Portfolio Mathematics introduces shortfall risk and the safety-first ratio; the Sharpe ratio treats upside and downside volatility alike. The annual review uses only the Sharpe ratio; tolerable drawdown is used in the tiers and IPS notes but not linked to downside-risk measures. | [annual-review.md](annual-review.md) 第三节 |
| 偏度、峰度与分布形状 / Skewness, kurtosis, and distribution shape | Level I 模块 *Statistical Measures of Asset Returns* 要求解释偏度和峰度。仓库讲了肥尾，但没有讲偏度（收益分布不对称）。/ The Level I module Statistical Measures of Asset Returns asks candidates to interpret skewness and kurtosis. The repository covers fat tails but not skewness (asymmetry of returns). | [tail-risk.md](tail-risk.md) |
| ETF 交易机制与跟踪差异 / ETF trading mechanics and tracking difference | Level II ETF 模块讲创建赎回、二级市场交易、折溢价和跟踪误差来源。仓库提到对冲 ETF 的跟踪误差，但没有解释 ETF 价格为何可能偏离净值、何时买卖价差较大。/ The Level II ETF module covers creation/redemption, secondary-market trading, premiums and discounts, and sources of tracking error. The repository mentions tracking error of hedged ETFs but not why an ETF price can deviate from NAV or when spreads are wider. | 新建 `etf-mechanics.md` 或并入费率笔记 / new etf-mechanics.md or merged into a fees note |
| 对冲成本与两国利差 / Hedge cost and the interest-rate differential | 远期汇率由两国利率差决定（利率平价），所以货币对冲的成本大致等于两国短期利差。仓库只说对冲成本受利差影响。/ Forward exchange rates are set by the interest-rate differential (interest rate parity), so currency-hedging cost roughly equals the short-term rate gap. The repository only says hedge cost is affected by the rate gap. | [currency-risk.md](currency-risk.md) 第三节 |
| 市场流动性与资金流动性 / Market liquidity vs funding liquidity | 市场流动性指能否以接近公允价格买卖资产；资金流动性指能否按时满足现金需求。区分两者有助于理解危机中“流动性消失”和个人被迫卖出的不同原因。/ Market liquidity is the ability to trade near fair value; funding liquidity is the ability to meet cash needs on time. Distinguishing them clarifies different causes of liquidity drying up in crises and of forced personal selling. | [tail-risk.md](tail-risk.md) 或 [cash-management.md](cash-management.md) |
| 相关性的局限与分散的边界 / Limits of correlation and diversification | 相关系数只衡量线性关系，且随时间变化；危机中相关性上升会削弱分散效果。仓库讲了危机中相关性上升，但没有讲相关系数本身的局限。/ Correlation measures only linear relationships and changes over time; rising correlations in crises weaken diversification. The repository covers rising crisis correlations but not the limits of the correlation coefficient itself. | [tail-risk.md](tail-risk.md) |
| 抽样误差与估计不确定性 / Sampling error and estimation uncertainty | Level I 模块 *Estimation and Inference* 讲抽样误差和样本均值的标准误。年度回顾已指出一年数据的夏普比率误差很大，但没有推广到波动率、相关性和预期回报的估计。/ The Level I module Estimation and Inference covers sampling error and the standard error of the sample mean. The annual review notes that a one-year Sharpe ratio has large error, but this is not extended to estimates of volatility, correlation, and expected return. | [annual-review.md](annual-review.md) 第四节 |

---

## 五、已排除：机构或职业分析师内容
## Excluded: Institutional or Professional-Analyst Content

以下 CFA 内容主要面向机构投资者或职业分析师，对个人长期被动投资者实际用处有限，不建议加入：
*The following CFA content mainly serves institutional investors or professional analysts and has limited practical use for an individual long-term passive investor; it is not recommended:*

- **GIPS（全球投资业绩标准）**：基金公司业绩报告标准。/ GIPS (Global Investment Performance Standards): performance-reporting standards for firms.
- **主动管理分析**：信息比率、主动管理基本定律、业绩归因。/ Analysis of active portfolio management: information ratio, fundamental law of active management, performance attribution.
- **衍生品定价**：期权定价、远期与期货定价、互换。/ Derivatives pricing: options, forwards and futures pricing, swaps.
- **VaR 的机构用法与风险治理**：银行、养老金、保险公司的风险计量与风险预算治理。/ Institutional use of VaR and risk governance: risk measurement and risk-budgeting governance at banks, pension funds, and insurers.
- **股票估值模型与财务报表分析**：股利贴现、自由现金流模型、比率分析。/ Equity valuation models and financial statement analysis: dividend discount, free-cash-flow models, ratio analysis.
- **固定收益信用分析细节**：信用评级、信用利差建模、结构化产品。/ Fixed-income credit analysis detail: credit ratings, credit-spread modeling, structured products.
- **多元回归、时间序列与机器学习**：Level II 量化方法的建模技术。/ Multiple regression, time-series, and machine learning: Level II quantitative modeling techniques.
- **养老金计划设计与资产管理行业结构**：DB/DC 计划的发起人视角、行业参与者。/ Pension plan design and asset management industry structure: sponsor view of DB/DC plans, industry participants.
- **金融科技、大数据与分布式账本**。/ Fintech, big data, and distributed ledger technology.
- **技术分析**：Level I Portfolio Management 中有 *Technical Analysis* 模块，但本仓库全面禁止技术分析，因此排除。/ Technical analysis: Level I Portfolio Management includes a Technical Analysis module, but this repository bans technical analysis entirely, so it is excluded.

---

## 六、说明
## Notes

- 本文只列出差距和建议位置，不修改任何现有文件；README 目录链接待总审后补充。
  *This note only lists gaps and suggested placements and changes no existing file; the README contents link is to be added after the overall review.*
- “部分覆盖”指仓库提到了该主题，但没有达到 CFA 对该主题的基本要求；“只字未提”指只出现名称或标为 TBD。
  *"Partial" means the repository mentions the topic but falls short of CFA's basic treatment; "barely mentioned" means only the name appears or it is marked TBD.*
- 任何新增内容都应遵守本仓库规则：不做技术分析，不预设 Jenny 未决定的规则，未确认的参数标 TBD。
  *Any new content should follow repository rules: no technical analysis, no assumed defaults for rules Jenny has not decided, and TBD for unconfirmed parameters.*

参考 / References：[底层信念](sections/core-beliefs.md)、[行为金融学](behavioral-finance.md)、[投资政策声明](investment-policy-statement.md)、[年度回顾](annual-review.md)、[资产配置分档](asset-allocation-tiers.md)、[回报顺序风险](sequence-of-returns-risk.md)、[退休后账户提取顺序](retirement-withdrawal-sequence.md)、[加拿大投资账户与税务结构](canadian-account-tax-structure.md)、[货币风险](currency-risk.md)、[尾部风险与极端事件](tail-risk.md)；CFA Institute Learning Outcome Statements（Level I Portfolio Management 2023；Level I Quantitative Methods、Ethical and Professional Standards 2025；Level II Portfolio Management 2024/2025）。

## 七、待讨论问题 / Open Questions

> 2026-12-28 整体收尾时汇总。以下是全仓库仍未解决、需要 Jenny 下次讨论决定的事项，按文件分组。能直接修正的问题已在本次修正；这里只列需要 Jenny 决定或补充的内容。决定之后，请在对应文件中更新，并在本节划掉该项。
> *Compiled during the 2026-12-28 overall wrap-up. These are the unresolved items across the repository that Jenny needs to decide in the next discussion, grouped by file. Issues that could be fixed directly were fixed in this pass; only items needing Jenny's decision or input are listed here. Once decided, update the relevant file and strike the item through in this section.*

### annual-review.md：8 个待定参数 / 8 TBD parameters

1. **总回报口径**：年度总回报用时间加权回报还是资金加权回报？/ Total-return basis: time-weighted or money-weighted?
2. **对比基准**：与哪些单一指数对比，具体代码和币种（加元或美元）？/ Benchmarks: which single indexes, with which tickers and currency (CAD or USD)?
3. **无风险利率**：夏普比率用 GIC 利率还是短期国债（国库券）收益率，期限多长？/ Risk-free rate: GIC or T-bill yield, and which term?
4. **波动率窗口**：夏普比率的波动率用本年度 12 个月的月度回报，还是更长窗口？/ Volatility window for the Sharpe ratio: the year's 12 monthly returns, or a longer window?
5. **有效前沿检查**：历史窗口多长，预期回报用什么方法估计？/ Efficient-frontier check: how long a historical window, and which expected-return method?
6. **“明显偏离”标准**：当前配置偏离前沿多少才算“明显偏离”（例如波动率或夏普比率差距）？/ "Clearly off" threshold: how far from the frontier counts as clearly off (e.g. a volatility or Sharpe gap)?
7. **CPI 序列**：判断跑赢通胀用哪一个 CPI 序列（例如加拿大 CPI 总指数）？/ CPI series: which series is used to judge beating inflation (e.g. Canada all-items CPI)?
8. **跑赢通胀的判断层面**：按组合整体还是逐类资产判断，看一年还是多年？/ Beating inflation: judged at portfolio or asset-class level, over one year or several?

### assets/commodities：两张未被引用的图片 / Two unreferenced images

- `assets/commodities/dynamic_backtest_comparison.png` 与 `assets/commodities/regime_excess_returns.png`：商品笔记删除均线相关回测后，这两张图不再被任何文件引用，生成它们的代码也已从 `commodities_analysis.py` 删除。~~**建议删除这两张图片**；是否删除由 Jenny 决定，本次保留。~~ **✅ 已解决（2026-12-28 Jenny 确认）：两张图片已删除。**
  *`assets/commodities/dynamic_backtest_comparison.png` and `assets/commodities/regime_excess_returns.png`: after the moving-average backtests were removed from the commodities note, no file references these two images, and the code that generated them has been removed from `commodities_analysis.py`. ~~**Proposal: delete both images.** Whether to delete them is Jenny's decision; they are kept for now.~~ **✅ Resolved (Jenny, 2026-12-28): both images deleted.***

### commodities-allocation.md 与 commodities_analysis.py：商品 / Commodities

- **现货与矿企/相关股票（minor）的比例计算方法：TBD**。规则已定：商品总敞口不变，只调整这一比例；比例算不出来就保持目标配置不动，不触发交易。需要 Jenny 决定比例如何计算。
  *The method for calculating the spot vs miner/related-equity (minor) ratio is TBD. The rule is settled: total commodity exposure stays unchanged and only this ratio is adjusted; if the ratio cannot be calculated, the target allocation stays unchanged and no trade is triggered. Jenny needs to decide how the ratio is calculated.*
- **代码清理：已完成**。`commodities_analysis.py` 中的均线动态切换代码，以及生成上述两张图的代码已删除。核对发现，原脚本实际上并没有因为均线预热而丢弃样本开头的交易日（静态回测一直从每对标的的第一个共同交易日开始），因此静态样本起点保持为每对标的的第一个共同交易日，并在脚本中注明这是样本起点。在同一份下载数据上，修改前后 17 对标的的静态回测、比值和通胀周期结果完全一致；图 1 也逐字节一致。笔记中的静态数字对应截至 2026-12-24 的数据，除原油期货一对外都能复现；`CL=F` / `XLE` 的纯现货 CAGR 笔记为 3.86%，按截至 2026-12-24 的数据重算为 3.88%，差异来自数据源修订，与本次代码修改无关。 **✅ 已解决（2026-12-28 Jenny 确认）：笔记已改为 3.88%。**
  *Code cleanup: done. The moving-average dynamic-switching code in `commodities_analysis.py` and the code generating the two images above were removed. On inspection, the original script did not actually drop the opening trading days as a moving-average warm-up (the static backtest always started on each pair's first common trading day), so the static sample start remains each pair's first common trading day and is documented in the script as the sample start. On the same downloaded data, the static backtests, ratios and inflation-regime results for all 17 pairs are identical before and after the change, and chart 1 is byte-identical. The note's static figures correspond to data through 2026-12-24 and reproduce except for one oil-futures pair: `CL=F` / `XLE` 100% spot CAGR is 3.86% in the note but 3.88% when recomputed with data through 2026-12-24, a difference caused by source-data revision, not by this code change. **✅ Resolved (Jenny, 2026-12-28): the note now shows 3.88%.***

### tax-aware-rebalancing.md

- **“optimizer” 的含义待 Jenny 答复**。这个词没有出现在文件中，来自之前的讨论；需要 Jenny 说明它指什么（例如某种优化计算或工具），再决定是否写入文件。
  *What "optimizer" means is pending Jenny's answer. The word does not appear in the file; it came up in an earlier discussion. Jenny needs to say what it refers to (for example some optimization calculation or tool) before deciding whether it belongs in the file.*
- 文件内 TBD：卖出各步骤的排序权重、最小交易金额、部分再平衡边界；同一资产在不同账户的落位冲突如何取舍；溢出顺序与各账户权重；TFSA 内的最大换手频率或最短持有期。
  *TBDs in the file: ordering weights among selling steps, minimum trade size, partial-rebalancing boundaries; tie-breaking when the same asset fits several accounts; overflow order and account weights; maximum turnover frequency or minimum holding period inside the TFSA.*

### asset-allocation-tiers.md

- **个人目标比例：TBD**。五档比例只是示例；需要 Jenny 决定自己的档位、个人目标比例和可承受回撤上限。
  *Personal target weights: TBD. The five tiers are illustrative; Jenny needs to choose her tier, personal target weights and maximum tolerable drawdown.*

### estate-planning-canada.md

- **遗嘱信托费用：TBD**（设立、每年 T3 申报、法律与会计费用）；Alter Ego Trust 的设立和持续费用：TBD；年金能否与遗嘱信托配合持有：TBD；Alter Ego Trust 设立人与信托的居民身份等条件：TBD。
  *Testamentary trust costs: TBD (setup, annual T3 filing, legal and accounting fees); Alter Ego Trust setup and ongoing costs: TBD; whether the annuity can be coordinated with a testamentary trust: TBD; residency and other conditions for the Alter Ego Trust settlor and trust: TBD.*

### investment-policy-statement.md

- 模板中的 `[TBD]` 占位符待 Jenny 填写：选定档位；股票、债券、REIT、商品、组合内现金的目标比例与允许区间；投资范围中的其他项、单一个股/行业上限、费率上限、杠杆上限；组合外应急储备、未来 1–3 年大额支出、退休现金流缓冲；各账户用途；对冲/不对冲比例；时间与精力边界；其他特殊约束；修订冷却期。
  *The `[TBD]` placeholders in the template are for Jenny to fill in: chosen tier; target weights and ranges for equities, bonds, REITs, commodities and in-portfolio cash; other universe items, single-stock/sector limit, fee ceiling, leverage limit; emergency reserve outside the portfolio, large expenses in the next 1–3 years, retirement cash-flow buffer; use of each account; hedged/unhedged split; time and energy limits; other unique constraints; amendment cooling-off period.*
- 第六节待定事项：个人回报目标、相对基准构成、实际回报目标与 CPI 序列；最大可接受回撤、波动率上限、压力测试情景与幅度；个人目标配置比例、集中上限、费率上限、杠杆上限；问卷评分区间与能力/意愿分组方式；修订冷却期长度。
  *Section 6 open items: personal return objective, benchmark composition, real-return target and CPI series; maximum tolerable drawdown, volatility ceiling, stress scenarios and magnitudes; personal target weights, concentration, fee and leverage limits; questionnaire score ranges and ability/willingness grouping; length of the amendment cooling-off period.*

### efficient-frontier-multi-asset.md

1. **数据源**：黄金、白银用 GLD/SLV 还是期货 GC=F/SI=F；全球股票用 URTH 还是 VT。/ Data sources: GLD/SLV or futures GC=F/SI=F for gold and silver; URTH or VT for global equities.
2. **样本期**：主样本（2014-10 至 2026-11）与较长样本的起止是否合适，是否加入更多样本期。/ Sample windows: whether the start and end of the main window (2014-10 to 2026-11) and the longer window are appropriate, and whether to add more windows.
3. **频率**：月度还是年度。/ Frequency: monthly or annual.
4. **期望回报**：算术平均还是几何回报。/ Expected return: arithmetic or geometric.
5. **无风险利率**：用 TB3MS 还是其他短期国债序列。/ Risk-free rate: TB3MS or another T-bill series.
6. **国库券是否进入多资产宇宙**：本文为了让 10% 波动率目标可行而纳入国库券；不含国库券时，风险资产的最小方差波动率为 10.26%。/ Whether T-bills belong in the multi-asset universe: they were included so the 10% volatility target is feasible; without them, the risky-only minimum-variance volatility is 10.26%.
7. **单一资产权重上限**：是否设置，设多少（文中 20% 仅为示意）。/ Single-asset weight cap: whether to set one, and at what level (20% in the note is illustrative).
8. **是否纳入比特币**。/ Whether to include Bitcoin.
9. **回报币种**：美元还是加元（本文把 XIC.TO 用 CADUSD=X 换成美元）。/ Return currency: USD or CAD (XIC.TO was converted to USD with CADUSD=X).
10. **股债对比的债券代理**：AGG 还是其他综合债券指数。/ Bond proxy for the stock+bond comparison: AGG or another aggregate bond index.
11. **波动率目标**：是否维持 10% / 15% / 20% / 25%。/ Whether the volatility targets stay at 10% / 15% / 20% / 25%.

### currency-risk.md

- TBD：当前持仓是否已按 50/50 执行，以及该比例适用于哪些资产类别；具体某只 ETF 是否对冲；对冲的利差成本与跟踪误差；债券仓位是否也套用 50/50；各券商直接换汇点差、Norbert's Gambit 费用与所需天数、IBKR 等低点差换汇费率；平均汇率的具体适用情形。
  *TBD: whether current holdings already implement 50/50 and which asset classes it applies to; whether a specific ETF is hedged; hedging differential costs and tracking error; whether bonds also use 50/50; broker conversion spreads, Norbert's Gambit fees and timing, low-spread conversion fees such as IBKR; when average exchange rates apply.*

### retirement-withdrawal-sequence.md

- TBD：目标低税档的具体选择；RRSP/RRIF 多出的税后资金去向；TFSA 不足时的处理顺序；RRSP 提款预扣税率；CPP 与 OAS 开始领取年龄及配合方式；RRIF 各年龄最低提取比例；OAS 回收起征点、比例与上限；GIS 门槛；资本利得纳入率；目标函数、约束权重、税档指数化与求解器；联邦与安省税档、基本免税额。
  *TBD: choice of target low tax bracket; destination of surplus after-tax RRSP/RRIF withdrawals; order when the TFSA is insufficient; RRSP withholding rates; CPP and OAS start ages and coordination; RRIF minimum percentages by age; OAS clawback threshold, rate and ceiling; GIS thresholds; capital gains inclusion rate; objective function, constraint weights, bracket indexation and solver; federal and Ontario brackets, basic personal amount.*

### sequence-of-returns-risk.md

- TBD：covered call 相对指数的回撤差异；Jenny 的必须开支金额与组合分配水平；现金垫放在哪类产品、补回的触发条件；与退休提取税务顺序的衔接规则；当前国库券收益率与通胀率。
  *TBD: drawdown difference of covered calls versus the index; Jenny's essential spending and portfolio distributions; which product holds the cash buffer and what triggers refilling it; coordination with the retirement withdrawal tax sequence; current T-bill yield and inflation rate.*

### canadian-account-tax-structure.md

- TBD：超额供款处罚比例；RRSP 提款预扣档；FHSA 参与期限与转 RRSP 细节；2026 年 Additional CESG 收入门槛；RESP 本金退回规则；2026 年资本利得纳入率是否维持 50%；资本损失抵扣与结转；联邦股息税收抵免比例；FHSA、RESP 的协定边缘情形；加拿大上市 ETF 持有美国 ETF 的多层预扣；借款利息扣除的个案适用；其他证券保证金与维持保证金；外国税收抵免能否完全抵掉预扣；具体 ETF 的分配构成。
  *TBD: over-contribution penalty; RRSP withholding tiers; FHSA participation period and RRSP transfer details; 2026 Additional CESG income thresholds; RESP contribution-refund rules; whether the 2026 capital gains inclusion rate stays at 50%; capital-loss deduction and carry rules; federal dividend tax credit rate; FHSA/RESP treaty edge cases; multi-layer withholding when a Canadian-listed ETF holds US ETFs; case-by-case interest deductibility; margin on other securities and maintenance margin; whether the foreign tax credit fully offsets withholding; distribution composition of specific ETFs.*

### estate-beneficiary.md

- TBD：配偶 TFSA 豁免供款的表格、期限与条件；受扶养子女/孙子女的认定与滚存条件；RRSP/RRIF 去世后至分配前价值变化的计税；遗产与受益人税负错配的具体条款；FHSA 配偶承接与非配偶受益人处理；RESP 继任供款人细则；视同出售滚存的条件与例外；安省遗产管理税门槛、税率与计算；成年子女联名账户的税务处理；具体法律适用（需咨询安省遗产律师）。
  *TBD: forms, deadlines and conditions for a spouse's TFSA exempt contribution; criteria and rollover conditions for dependent children/grandchildren; taxation of RRSP/RRIF value changes between death and distribution; provisions on estate/beneficiary tax mismatch; FHSA spouse succession and non-spouse beneficiaries; RESP successor subscriber details; conditions and exceptions for deemed-disposition rollover; Ontario estate administration tax threshold, rates and calculation; tax treatment of joint accounts with adult children; specific legal application (consult an Ontario estate lawyer).*

### cost-of-ownership.md

- TBD：律师费、产权保险、验房报价，新房 HST、交割调整、登记与搬家费；当前房贷利率；公寓管理费；出租房资本利得纳入率是否维持 50%；车辆注册等实际费用；2026 年豪车奢侈品税是否适用及门槛；二手车贬值；保险、燃油、保养实际报价；出售房屋费用与 ETF 出售税款；十年交通便利的价值。
  *TBD: legal fees, title insurance, inspection quotes, new-home HST, closing adjustments, registration and moving costs; current mortgage rates; condo fees; whether the rental capital gains inclusion rate stays at 50%; actual vehicle registration fees; whether the 2026 luxury car tax applies and its threshold; used-car depreciation; actual insurance, fuel and maintenance quotes; home selling costs and ETF sale taxes; value of ten years of transportation.*

### personal-and-self-employment-tax.md

- TBD：车辆费用记录要求与当年限额；CCA 各类别 2026 年折旧率；十省中位收入有效税率（口径也需确定）；雇主 RRSP/养老金匹配金额。
  *TBD: vehicle-expense record rules and current limits; 2026 CCA rates by class; median-income effective tax rates for ten provinces (the definition also needs settling); employer RRSP/pension matching amounts.*

### active-ventures-vs-passive.md

- TBD：具体行业和品牌的实际利润率；翻新转卖的土地转让税、佣金与短期转售税务处理；示例中的实际个人税率。
  *TBD: actual margins for specific industries and brands; land transfer tax, commissions and short-term resale tax treatment for flips; actual personal tax rates in the examples.*

### 页脚统一 / Footer consistency

- 22 篇较早的文件原来没有统一页脚。 **✅ 已解决（2026-12-28 Jenny 确认）：已全部补上「信息整理，不是买卖建议」。**
  *22 older files lacked the standard footer. **✅ Resolved (Jenny, 2026-12-28): the standard footer was added to all of them.***

### README.md

- 按“纯目录”要求，README 中单独的“禁止技术分析”段落已删除；该规则保留在 [底层信念](sections/core-beliefs.md)，底层信念的目录摘要也写明了禁止技术分析和三个核心问题。~~**是否恢复 README 中的这段说明，请 Jenny 决定。**~~ **✅ 已解决（2026-12-28 Jenny 确认）：已恢复到 README 目录之前。**
  *Following the pure table-of-contents instruction, the standalone "no technical analysis" paragraph in the README was removed; the rule remains in [Core Beliefs](sections/core-beliefs.md), and the core-beliefs summary line also states the ban and the three core questions. ~~**Jenny to decide whether to restore that paragraph in the README.**~~ **✅ Resolved (Jenny, 2026-12-28): restored above the README table of contents.***

---

> 信息整理，不是买卖建议。
> *Information summary, not buy/sell advice.*

[返回 README](README.md)
