# Black-Litterman 模型
# Black-Litterman Model

> 与主文档同一风格：底层逻辑优先，强调不确定性与纪律。不构成投资建议。
> *Same style as the main document: logic first, with emphasis on uncertainty and discipline. Not investment advice.*

---

## 核心问题
## The Problem It Addresses

经典均值-方差优化（Markowitz）对预期回报输入极度敏感。小的估计误差会产出极端、不稳定的权重。纯均衡方法（如反向优化得到的市场隐含回报）又无法融入投资者自己的观点。

Black-Litterman 提供了一种贝叶斯方式，把市场均衡回报与投资者观点结合起来，产出更稳定、更合理的预期回报与权重。

*Mean-variance optimization is extremely sensitive to expected-return inputs. Small estimation errors produce extreme weights. Pure equilibrium methods cannot incorporate an investor’s own views. Black-Litterman is a Bayesian approach that blends market-equilibrium returns with investor views to produce more stable results.*

---

## 基本思路
## Basic Approach

1. 从市场组合（或代理）出发，用反向优化得到均衡隐含预期回报（隐含的风险溢价）。
2. 投资者可以表达相对或绝对观点（例如“资产 A 比资产 B 高 2%”），并给出观点的置信度。
3. 模型把均衡先验与观点后验结合，得到调整后的预期回报。
4. 再用这些回报做均值-方差优化，得到最终权重。

置信度越高，最终结果越靠近投资者观点；置信度越低，越靠近市场均衡。

*Start from the market portfolio and reverse-optimize to obtain equilibrium implied returns. Express views with confidence levels. The model combines the prior with the views. Higher confidence pulls results toward the views; lower confidence stays closer to equilibrium.*

---

## 实用价值与局限
## Practical Value and Limitations

- 减少极端权重，提高组合稳定性。
- 允许有纪律地表达主动观点，而不是完全抛弃市场信息。
- 仍依赖输入质量：观点本身若有偏，结果也会有偏。
- 实施需要估计协方差、选择市场代理、设定置信度，对普通投资者有一定复杂度。

*It reduces extreme weights and allows disciplined expression of views without discarding market information. Results still depend on the quality of the views and inputs. Implementation has complexity for most individual investors.*

---

## 在整体框架中的位置
## Role in the Framework

对大多数长期投资者，宽基核心 + 规则再平衡已经足够。Black-Litterman 更适合有明确、可量化观点且希望系统化处理不确定性的场合。它与“先写目标比例、再执行”的纪律并不冲突，反而提供了一种把观点转化为权重的结构化方法。

*For most long-term investors, broad core holdings plus rule-based rebalancing are sufficient. Black-Litterman is useful when one has clear, quantifiable views and wants a structured way to handle uncertainty. It is compatible with writing target weights first.*

---

## 免责声明
## Disclaimer

仅供信息参考，不是投资建议。模型结果依赖于输入假设。本金存在亏损风险。
*Informational only. Not investment advice. Results depend on inputs. Principal is at risk.*

---

> 信息整理，不是买卖建议。
> *Information summary, not buy/sell advice.*
