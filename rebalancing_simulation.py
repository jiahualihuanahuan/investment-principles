#!/usr/bin/env python3
"""Reproducible rebalancing simulation. 模拟数据，非实盘回测.
Simulated data, not a live backtest. No real market data are used.
Run: python rebalancing_simulation.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets" / "rebalancing"
SEED = 42
INITIAL = 100_000.0
TARGET = np.array([0.60, 0.40])
DAYS = 252
YEARS = 15
COST = 0.0005          # 5 bp per side
INCLUSION = 0.50
MARGINAL = 0.4341
TAX_RATE = INCLUSION * MARGINAL

# Each entry: duration in years, equity log-drift, equity vol,
# bond log-drift, bond vol, correlation. Hypothetical regimes.
REGIMES = [
    (3.0,  0.12, 0.15, 0.030, 0.05, -0.10),  # bull
    (1.0, -0.32, 0.28, 0.050, 0.07, -0.35),  # equity crash
    (2.0,  0.15, 0.18, 0.025, 0.05, -0.10),  # recovery
    (1.0, -0.18, 0.22, -0.100, 0.09,  0.45),  # inflation: both fall
    (3.0,  0.12, 0.16, 0.035, 0.05,  0.10),  # bull
    (0.5, -0.40, 0.28, 0.040, 0.07, -0.30),  # short drawdown
    (4.5,  0.09, 0.16, 0.035, 0.05,  0.00),  # normal growth
]

STRATEGIES = {
    "none": "无再平衡\nNo rebalancing",
    "annual": "年度再平衡\nAnnual",
    "5": "5% 阈值\n5 pp threshold",
    "10": "10% 阈值\n10 pp threshold",
}
LABELS = {
    "none": "无再平衡 No rebalancing",
    "annual": "年度再平衡 Annual",
    "5": "5% 阈值 5 pp threshold",
    "10": "10% 阈值 10 pp threshold",
}
COLORS = {"none": "#6b7280", "annual": "#2563eb", "5": "#d97706", "10": "#059669"}
STYLES = {"none": "-", "annual": "-", "5": "--", "10": "-."}


def generate(seed=SEED, conditioned=True):
    rng = np.random.default_rng(seed)
    rows = []
    for duration, me, ve, mb, vb, rho in REGIMES:
        n = int(round(duration * DAYS))
        z = rng.standard_normal((n, 2))
        # Center and standardize shocks within each regime so the
        # illustrative path follows the specified regime parameters.
        if conditioned:
            z = (z - z.mean(axis=0)) / z.std(axis=0)
        e = z[:, 0]
        b = rho * z[:, 0] + np.sqrt(1 - rho**2) * z[:, 1]
        logs = np.column_stack([
            me / DAYS + ve / np.sqrt(DAYS) * e,
            mb / DAYS + vb / np.sqrt(DAYS) * b,
        ])
        rows.append(np.expm1(logs))
    return np.vstack(rows)


def simulate(returns, strategy):
    values = INITIAL * TARGET.copy()
    acb = values.copy()  # Canadian average adjusted cost base
    path = [INITIAL]
    weights = [TARGET[0]]
    events = trades = 0
    fees = 0.0
    yearly = 0.0
    carry = 0.0
    tax = 0.0
    realized_total = 0.0

    for t, r in enumerate(returns, start=1):
        values *= 1.0 + r
        w = values[0] / values.sum()
        trigger = False
        if strategy == "annual":
            trigger = t % DAYS == 0
        elif strategy in ("5", "10"):
            trigger = abs(w - TARGET[0]) >= int(strategy) / 100.0 - 1e-12
        # No rebalancing at the final observation: nothing remains to hold.
        if t == len(returns):
            trigger = False

        if trigger and abs(w - TARGET[0]) > 1e-10:
            total = values.sum()
            s = int(np.argmax(values / total - TARGET))
            b = 1 - s
            # Solve for the amount sold so that after both fees the
            # portfolio is exactly at target weights.
            x = (values[s] - TARGET[s] * total) / (
                1.0 - TARGET[s] * COST * (2.0 - COST)
            )
            sell_fee = COST * x
            proceeds = x - sell_fee
            buy_fee = COST * proceeds
            buy = proceeds - buy_fee
            basis_sold = acb[s] * x / values[s]
            gain = proceeds - basis_sold
            yearly += gain
            realized_total += gain
            acb[s] -= basis_sold
            values[s] -= x
            values[b] += buy
            acb[b] += buy + buy_fee
            fees += sell_fee + buy_fee
            events += 1
            trades += 2

        if t % DAYS == 0:
            net = yearly
            if net < 0:
                carry += -net
                net = 0.0
            else:
                used = min(carry, net)
                carry -= used
                net -= used
            tax += net * TAX_RATE
            yearly = 0.0

        path.append(float(values.sum()))
        weights.append(float(values[0] / values.sum()))

    path = np.array(path)
    weights = np.array(weights)
    daily = path[1:] / path[:-1] - 1.0
    dd = path / np.maximum.accumulate(path) - 1.0
    final = float(path[-1])
    final_sale_fees = COST * final
    final_gain = final - final_sale_fees - float(acb.sum())
    final_tax = max(0.0, final_gain - carry) * TAX_RATE
    after_tax = final - tax
    liquidated = final - final_sale_fees - tax - final_tax
    metrics = {
        "final_value": final,
        "total_return_pct": (final / INITIAL - 1) * 100,
        "cagr_pct": ((final / INITIAL) ** (1 / YEARS) - 1) * 100,
        "volatility_pct": float(np.std(daily, ddof=1) * np.sqrt(DAYS) * 100),
        "max_drawdown_pct": float(dd.min() * 100),
        "rebalance_events": events,
        "trades": trades,
        "transaction_costs": fees,
        "realized_gains": realized_total,
        "tax_nonregistered": tax,
        "tax_tfsa_rrsp": 0.0,
        "after_tax_value": after_tax,
        "after_tax_return_pct": (after_tax - INITIAL) / INITIAL * 100,
        "final_liquidation_tax": final_tax,
        "liquidated_value": liquidated,
        "final_equity_pct": float(weights[-1] * 100),
        "mean_abs_drift_pp": float(np.mean(np.abs(weights - TARGET[0])) * 100),
        "max_equity_pct": float(weights.max() * 100),
    }
    return metrics, path, dd, weights


def setup_font():
    candidates = [
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc",
    ]
    for c in candidates:
        if Path(c).exists():
            font_manager.fontManager.addfont(c)
            plt.rcParams["font.family"] = font_manager.FontProperties(fname=c).get_name()
            plt.rcParams["axes.unicode_minus"] = False
            return True
    return False


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cjk = setup_font()
    returns = generate()
    assert len(returns) == DAYS * YEARS
    results = {k: simulate(returns, k) for k in STRATEGIES}
    table = pd.DataFrame({k: v[0] for k, v in results.items()}).T

    # Additional paths under the same hypothetical regime assumptions.
    extra = {k: [] for k in STRATEGIES}
    for seed in range(1000, 1100):
        rr = generate(seed, conditioned=False)
        for k in STRATEGIES:
            extra[k].append(simulate(rr, k)[0])
    robust = pd.DataFrame({k: pd.DataFrame(v).median() for k, v in extra.items()}).T

    plt.rcParams.update({"font.size": 11, "axes.spines.top": False,
                         "axes.spines.right": False})
    banner = ("Simulated Data — Not a Live Backtest (模拟数据，非实盘回测)"
              if cjk else "Simulated Data — Not a Live Backtest")

    def tr(zh, en):
        return zh if cjk else en

    def frame(title):
        fig, ax = plt.subplots(figsize=(11, 6.4))
        fig.suptitle(title, fontsize=16, fontweight="bold", y=0.985)
        fig.text(0.5, 0.905, banner, ha="center", va="center", fontsize=12,
                 color="#991b1b",
                 bbox=dict(boxstyle="round,pad=0.35", fc="#fef2f2", ec="#fecaca"))
        ax.grid(True, alpha=0.25)
        ax.set_axisbelow(True)
        return fig, ax

    def save(fig, name):
        fig.tight_layout(rect=(0, 0, 1, 0.875))
        fig.savefig(OUT / name, dpi=160, facecolor="white")
        plt.close(fig)

    x = np.arange(DAYS * YEARS + 1) / DAYS

    def shade(ax):
        start = 0.0
        for duration, me, *_ in REGIMES:
            if me < 0:
                ax.axvspan(start, start + duration, color="#ef4444", alpha=0.07, lw=0)
            start += duration
        ax.set_xlim(0, YEARS)
        ax.set_xticks(range(0, YEARS + 1))
        ax.set_xlabel(tr("模拟年份（红色区域为预设下跌阶段）", "Simulation year (shaded: downturn regimes)"))

    fig, ax = frame(tr("60/40 组合净值曲线对比", "60/40 Portfolio Value Comparison"))
    for k, (_, path, _, _) in results.items():
        ax.plot(x, path, label=LABELS[k] if cjk else k, color=COLORS[k],
                ls=STYLES[k], lw=1.8)
    shade(ax)
    ax.set_ylabel(tr("组合净值（加元，税前）", "Portfolio value (CAD, before tax)"))
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: "$" + format(v, ",.0f")))
    ax.legend(loc="upper left", frameon=True)
    save(fig, "equity_curve.png")

    fig, ax = frame(tr("60/40 组合回撤对比", "60/40 Portfolio Drawdown Comparison"))
    for k, (m, _, dd, _) in results.items():
        suffix = tr("最大回撤", "max drawdown")
        ax.plot(x, dd * 100, label=f"{LABELS[k] if cjk else k} ({suffix} {m['max_drawdown_pct']:.1f}%)",
                color=COLORS[k], ls=STYLES[k], lw=1.5)
    shade(ax)
    ax.set_ylabel(tr("距前高回撤 (%)", "Drawdown from peak (%)"))
    lo = min(float(v[2].min() * 100) for v in results.values())
    ax.set_ylim(lo * 1.12, abs(lo) * 0.48)
    ax.legend(loc="upper center", ncol=2, frameon=True, fontsize=10)
    save(fig, "drawdown.png")

    fig, axes = plt.subplots(1, 2, figsize=(12, 6.2))
    fig.suptitle(tr("再平衡交易次数与估算税务成本", "Rebalancing Trades and Estimated Tax Cost"),
                 fontsize=16, fontweight="bold", y=0.985)
    fig.text(0.5, 0.905, banner, ha="center", va="center", fontsize=12, color="#991b1b",
             bbox=dict(boxstyle="round,pad=0.35", fc="#fef2f2", ec="#fecaca"))
    keys = list(STRATEGIES)
    pos = np.arange(len(keys))
    ticks = [STRATEGIES[k] if cjk else k for k in keys]
    trades = [results[k][0]["trades"] for k in keys]
    bars = axes[0].bar(pos, trades, color=[COLORS[k] for k in keys], width=0.62)
    axes[0].set_title(tr("交易笔数（每次再平衡 = 1 卖 + 1 买）", "Trades (each rebalance = 1 sell + 1 buy)"), pad=12)
    axes[0].set_ylabel(tr("交易笔数", "Number of trades"))
    axes[0].bar_label(bars, labels=[str(v) for v in trades], padding=3)
    axes[0].set_ylim(0, max(max(trades), 1) * 1.18)

    width = 0.36
    paid = [results[k][0]["tax_nonregistered"] for k in keys]
    deferred = [results[k][0]["final_liquidation_tax"] for k in keys]
    b1 = axes[1].bar(pos - width / 2, paid, width, label=tr("期间再平衡估算税", "Tax during rebalancing"), color="#2563eb")
    b2 = axes[1].bar(pos + width / 2, deferred, width, label=tr("期末全部卖出估算税", "Tax on final liquidation"), color="#93c5fd")
    axes[1].set_title(tr("非注册账户估算资本利得税", "Estimated non-registered capital gains tax"), pad=12)
    axes[1].set_ylabel(tr("估算税额（加元）", "Estimated tax (CAD)"))
    for bars_ in (b1, b2):
        axes[1].bar_label(bars_, labels=["$" + format(v, ",.0f") for v in bars_.datavalues], padding=3, fontsize=9)
    axes[1].set_ylim(0, max(max(paid), max(deferred), 1) * 1.28)
    axes[1].legend(loc="upper right", fontsize=10)
    for ax in axes:
        ax.set_xticks(pos)
        ax.set_xticklabels(ticks)
        ax.grid(True, axis="y", alpha=0.25)
        ax.set_axisbelow(True)
    fig.tight_layout(rect=(0, 0, 1, 0.875))
    fig.savefig(OUT / "trades_and_tax.png", dpi=160, facecolor="white")
    plt.close(fig)

    pd.set_option("display.width", 200)
    pd.set_option("display.max_columns", 30)
    print("模拟数据，非实盘回测 / Simulated data, not a live backtest")
    print(table.round(2).T.to_string())
    print("\nMedian across 100 additional simulated paths (seeds 1000-1099)")
    print(robust.round(2).T.to_string())


if __name__ == "__main__":
    main()
