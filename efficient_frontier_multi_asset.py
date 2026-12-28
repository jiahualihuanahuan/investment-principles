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
