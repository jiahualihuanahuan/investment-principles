#!/usr/bin/env python3
"""
Commodities Spot vs. Producer Equity Analysis & Dynamic Allocation Backtest
大宗商品现货与矿股/生产商股票历史比值、周期表现与动态配置回测脚本

Data sources:
- Yahoo Finance (yfinance, auto_adjust=True Adjusted Close)
- FRED US CPI All Urban Consumers (CPIAUCSL, monthly YoY %)

Disclaimer: 模拟数据/历史数据，非投资建议 (Historical/Simulated Data, Not Investment Advice).
"""

from __future__ import annotations

import io
import json
import os
from dataclasses import dataclass
from typing import Dict, List, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
import yfinance as yf

# =============================================================================
# Configurable Parameters (可配置参数)
# =============================================================================
START_DATE = "2004-01-01"
CPI_HIGH_THRESHOLD = 3.0        # CPI YoY >= 3.0% -> Inflationary regime
SMA_WINDOW = 200                # 200-day moving average for trend / Risk-On
STATIC_SPOT_WEIGHT = 0.70       # Static 70% Spot / 30% Producer
DYN_BULL_SPOT_WEIGHT = 0.50     # Dynamic Uptrend: 50% Spot / 50% Producer
DYN_BEAR_SPOT_WEIGHT = 0.85     # Dynamic Downtrend (Conservative): 85% Spot / 15% Producer
DYN_AGG_BEAR_SPOT_WEIGHT = 1.00 # Dynamic Downtrend (Aggressive): 100% Spot / 0% Producer
TX_COST_BPS = 10.0              # 10 bps one-way transaction cost sensitivity
TRADING_DAYS = 252

REPO_DIR = os.path.dirname(os.path.abspath(__file__))
ASSET_DIR = os.path.join(REPO_DIR, "assets", "commodities")
SUMMARY_JSON = os.path.join(ASSET_DIR, "analysis_summary.json")

# Clean palette (slate / navy / muted gold / copper / teal / crimson)
COLORS = {
    "navy": "#1B365D",
    "slate": "#4A607A",
    "gold": "#C59B27",
    "copper": "#B86B35",
    "teal": "#1F7A7A",
    "crimson": "#B23A48",
    "muted": "#8C9AA8",
    "bg": "#FAFBFC",
    "grid": "#E2E8F0",
    "shade_inf": "#FDE8D7",
}

# Set clean typography (use DejaVu Sans / Noto Sans CJK SC so both EN & ZH render cleanly)
plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "DejaVu Sans", "Arial"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "white"
plt.rcParams["axes.facecolor"] = COLORS["bg"]


@dataclass
class PairSpec:
    key: str
    category: str
    label: str
    spot: str
    producer: str
    note: str = ""
    min_date: str | None = None


PAIRS: List[PairSpec] = [
    PairSpec("gold_gdx", "Precious Metals", "Gold: GDX / GLD", "GLD", "GDX", "Large-cap gold miners vs spot gold ETF"),
    PairSpec("gold_gdxj", "Precious Metals", "Gold Jr: GDXJ / GLD", "GLD", "GDXJ", "Junior gold miners vs spot gold ETF"),
    PairSpec("silver_sil", "Precious Metals", "Silver: SIL / SLV", "SLV", "SIL", "Silver miners ETF vs spot silver ETF"),
    PairSpec("pgm_sbsw", "Precious Metals", "Platinum: SBSW / PPLT", "PPLT", "SBSW", "No pure PGM miner ETF; SBSW is single-company proxy"),
    PairSpec("copper_cper", "Industrial Metals", "Copper: COPX / CPER", "CPER", "COPX", "Copper miners ETF vs copper futures ETF"),
    PairSpec("copper_hg_copx", "Industrial Metals", "Copper: COPX / HG=F", "HG=F", "COPX", "Copper miners ETF vs COMEX copper futures"),
    PairSpec("copper_hg_fcx", "Industrial Metals", "Copper: FCX / HG=F", "HG=F", "FCX", "Freeport-McMoRan vs COMEX copper futures"),
    PairSpec("oil_uso", "Energy", "Oil: XLE / USO", "USO", "XLE", "Energy equities vs USO (USO has severe contango roll drag)"),
    PairSpec("oil_clf", "Energy", "Oil: XLE / CL=F", "CL=F", "XLE", "Energy equities vs WTI front-month futures (excl. negative 2020-04-20)"),
    PairSpec("uranium_urnm", "Nuclear / Uranium", "Uranium: URNM / SRUUF", "SRUUF", "URNM", "Uranium miners ETF vs Sprott Physical Uranium Trust"),
    PairSpec("uranium_ura", "Nuclear / Uranium", "Uranium: URA / SRUUF", "SRUUF", "URA", "URA is a miner ETF (not spot) vs SRUUF physical trust"),
    PairSpec("uranium_ccj", "Nuclear / Uranium", "Uranium: CCJ / SRUUF", "SRUUF", "CCJ", "Cameco vs Sprott Physical Uranium Trust"),
    PairSpec("lithium_alb", "Battery / Lithium", "Lithium*: ALB / LIT", "LIT", "ALB", "No US spot lithium ETF; LIT is battery/equity ETF, not spot"),
    PairSpec("lithium_sqm", "Battery / Lithium", "Lithium*: SQM / LIT", "LIT", "SQM", "No US spot lithium ETF; LIT is battery/equity ETF, not spot"),
    PairSpec("crypto_wgmi", "Crypto", "BTC: WGMI / BTC-USD", "BTC-USD", "WGMI", "Bitcoin miners ETF vs BTC spot (since WGMI inception 2022)"),
    PairSpec("crypto_basket", "Crypto", "BTC: MARA+RIOT / BTC-USD", "BTC-USD", "BTC_MINER_EW", "Equal-weight MARA/RIOT basket vs BTC (post-2020 pure-mining era)", min_date="2020-01-01"),
    PairSpec("crypto_ibit", "Crypto", "BTC ETF: WGMI / IBIT", "IBIT", "WGMI", "Bitcoin miners ETF vs IBIT spot ETF (since Jan 2024)"),
]

CORE_SIX_KEYS = [
    "gold_gdx",
    "silver_sil",
    "copper_cper",
    "oil_clf",
    "uranium_urnm",
    "crypto_wgmi",
]


def fetch_market_data() -> Tuple[pd.DataFrame, pd.Series]:
    tickers = [
        "GLD", "IAU", "GDX", "GDXJ", "SLV", "SIL", "PPLT", "PALL", "SBSW",
        "CPER", "HG=F", "COPX", "FCX",
        "USO", "CL=F", "XLE", "XOM", "CVX",
        "SRUUF", "URNM", "URA", "CCJ",
        "LIT", "ALB", "SQM",
        "BTC-USD", "IBIT", "MARA", "RIOT", "WGMI",
        "SPY", "^VIX",
    ]
    raw = yf.download(tickers, start=START_DATE, auto_adjust=True, progress=False)["Close"]
    if isinstance(raw, pd.Series):
        raw = raw.to_frame()
    # Retry any ticker that failed due to transient Yahoo rate limits
    for t in tickers:
        if t not in raw.columns or raw[t].dropna().empty:
            s = yf.download(t, start=START_DATE, auto_adjust=True, progress=False)["Close"]
            if isinstance(s, pd.DataFrame):
                s = s.iloc[:, 0]
            raw[t] = s
    raw.index = pd.to_datetime(raw.index).tz_localize(None)
    raw = raw.sort_index()

    # Clean non-positive futures prices (e.g. WTI CL=F on 2020-04-20 was -37.63)
    for col in ["CL=F", "HG=F"]:
        if col in raw.columns:
            raw.loc[raw[col] <= 0, col] = np.nan

    # Build equal-weight MARA/RIOT basket (rebased to 100 on 2020-01-02)
    mr = raw[["MARA", "RIOT"]].dropna()
    mr_ret = mr.pct_change().dropna()
    ew_ret = 0.5 * mr_ret["MARA"] + 0.5 * mr_ret["RIOT"]
    raw["BTC_MINER_EW"] = (1.0 + ew_ret).cumprod() * 100.0

    # Fetch FRED CPIAUCSL
    resp = requests.get("https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL", timeout=20)
    resp.raise_for_status()
    cpi_df = pd.read_csv(io.StringIO(resp.text))
    cpi_df.columns = ["date", "cpi"]
    cpi_df["date"] = pd.to_datetime(cpi_df["date"])
    cpi_df["cpi"] = pd.to_numeric(cpi_df["cpi"], errors="coerce")
    cpi_df = cpi_df.dropna().set_index("date").sort_index()
    cpi_yoy = cpi_df["cpi"].pct_change(12) * 100.0
    # Shift by 1 month to reflect publication lag (avoid look-ahead bias)
    cpi_yoy_lagged = cpi_yoy.shift(1)
    cpi_daily = cpi_yoy_lagged.reindex(raw.index, method="ffill")

    return raw, cpi_daily


def compute_perf_metrics(returns: pd.Series) -> Dict[str, float]:
    r = returns.dropna()
    if len(r) < 30:
        return {}
    n_years = (r.index[-1] - r.index[0]).days / 365.25
    eq = (1.0 + r).cumprod()
    total_ret = float(eq.iloc[-1] - 1.0)
    cagr = float(eq.iloc[-1] ** (1.0 / n_years) - 1.0) if n_years > 0 else np.nan
    ann_vol = float(r.std(ddof=1) * np.sqrt(TRADING_DAYS))
    sharpe = float((r.mean() * TRADING_DAYS) / ann_vol) if ann_vol > 0 else np.nan
    dd = eq / eq.cummax() - 1.0
    max_dd = float(dd.min())
    calmar = float(cagr / abs(max_dd)) if max_dd < 0 else np.nan
    return {
        "n_days": int(len(r)),
        "years": round(n_years, 2),
        "total_ret_pct": round(total_ret * 100, 2),
        "cagr_pct": round(cagr * 100, 2),
        "ann_vol_pct": round(ann_vol * 100, 2),
        "sharpe_rf0": round(sharpe, 2),
        "max_dd_pct": round(max_dd * 100, 2),
        "calmar": round(calmar, 2),
    }


def backtest_pair(
    spot: pd.Series,
    prod: pd.Series,
    static_spot_w: float = STATIC_SPOT_WEIGHT,
    dyn_bull_spot_w: float = DYN_BULL_SPOT_WEIGHT,
    dyn_bear_spot_w: float = DYN_BEAR_SPOT_WEIGHT,
    tx_bps: float = TX_COST_BPS,
) -> Tuple[pd.DataFrame, Dict[str, Dict[str, float]]]:
    df = pd.concat([spot.rename("spot"), prod.rename("prod")], axis=1).dropna()
    rets = df.pct_change().dropna()
    sma200 = df["spot"].rolling(SMA_WINDOW).mean()
    # Lag trend signal by 1 day to eliminate look-ahead bias
    bull_signal = (df["spot"] > sma200).shift(1).reindex(rets.index)
    valid_idx = bull_signal.dropna().index
    rets = rets.loc[valid_idx]
    bull_signal = bull_signal.loc[valid_idx].astype(bool)

    # Monthly rebalance dates (first trading day of each new month)
    month_change = rets.index.to_series().dt.to_period("M").ne(
        rets.index.to_series().dt.to_period("M").shift(1)
    )

    def simulate_weights(target_spot_w: pd.Series, apply_cost: bool = False) -> Tuple[pd.Series, float]:
        w_spot = float(target_spot_w.iloc[0])
        port_rets = []
        total_turnover = 0.0
        for dt, row in rets.iterrows():
            r_s = float(row["spot"])
            r_p = float(row["prod"])
            cost = 0.0
            if bool(month_change.loc[dt]):
                tgt = float(target_spot_w.loc[dt])
                turnover = abs(tgt - w_spot)
                total_turnover += turnover
                if apply_cost:
                    cost = turnover * 2.0 * (tx_bps / 10000.0)
                w_spot = tgt
            pr = w_spot * r_s + (1.0 - w_spot) * r_p - cost
            port_rets.append(pr)
            # Drift weights after daily return
            denom = 1.0 + w_spot * r_s + (1.0 - w_spot) * r_p
            if denom > 0:
                w_spot = (w_spot * (1.0 + r_s)) / denom
        s = pd.Series(port_rets, index=rets.index)
        years = (rets.index[-1] - rets.index[0]).days / 365.25
        ann_turnover = (total_turnover / years) * 100.0 if years > 0 else 0.0
        return s, round(ann_turnover, 1)

    w_static = pd.Series(static_spot_w, index=rets.index)
    w_dyn_cons = pd.Series(np.where(bull_signal, dyn_bull_spot_w, dyn_bear_spot_w), index=rets.index)
    w_dyn_agg = pd.Series(np.where(bull_signal, dyn_bull_spot_w, DYN_AGG_BEAR_SPOT_WEIGHT), index=rets.index)

    r_spot = rets["spot"]
    r_prod = rets["prod"]
    r_static, to_static = simulate_weights(w_static, apply_cost=False)
    r_dyn_cons, to_dyn_cons = simulate_weights(w_dyn_cons, apply_cost=False)
    r_dyn_cons_net, _ = simulate_weights(w_dyn_cons, apply_cost=True)
    r_dyn_agg, to_dyn_agg = simulate_weights(w_dyn_agg, apply_cost=False)
    r_dyn_agg_net, _ = simulate_weights(w_dyn_agg, apply_cost=True)

    strat_rets = pd.DataFrame({
        "100% Spot": r_spot,
        "100% Producer": r_prod,
        "Static 70/30": r_static,
        "Dynamic 50/50-85/15": r_dyn_cons,
        "Dynamic 50/50-85/15 (Net 10bps)": r_dyn_cons_net,
        "Dynamic 50/50-100/0": r_dyn_agg,
        "Dynamic 50/50-100/0 (Net 10bps)": r_dyn_agg_net,
    })

    metrics = {}
    turnovers = {
        "100% Spot": 0.0,
        "100% Producer": 0.0,
        "Static 70/30": to_static,
        "Dynamic 50/50-85/15": to_dyn_cons,
        "Dynamic 50/50-85/15 (Net 10bps)": to_dyn_cons,
        "Dynamic 50/50-100/0": to_dyn_agg,
        "Dynamic 50/50-100/0 (Net 10bps)": to_dyn_agg,
    }
    for col in strat_rets.columns:
        m = compute_perf_metrics(strat_rets[col])
        m["ann_turnover_pct"] = turnovers[col]
        metrics[col] = m

    return strat_rets, metrics


def analyze_regimes(
    spot: pd.Series,
    prod: pd.Series,
    cpi_daily: pd.Series,
    spy_bull: pd.Series,
) -> Dict[str, Dict[str, float]]:
    df = pd.concat([spot.rename("spot"), prod.rename("prod")], axis=1).dropna()
    rets = df.pct_change().dropna()
    sma200 = df["spot"].rolling(SMA_WINDOW).mean()
    comm_bull = (df["spot"] > sma200).shift(1).reindex(rets.index)
    cpi = cpi_daily.reindex(rets.index)
    spy_b = spy_bull.reindex(rets.index)

    def reg_stats(mask: pd.Series) -> Dict[str, float]:
        m = mask.fillna(False)
        sub = rets.loc[m]
        if len(sub) < 20:
            return {"days": int(len(sub))}
        s_ann = float(sub["spot"].mean() * TRADING_DAYS * 100)
        p_ann = float(sub["prod"].mean() * TRADING_DAYS * 100)
        return {
            "days": int(len(sub)),
            "spot_ann_ret_pct": round(s_ann, 2),
            "prod_ann_ret_pct": round(p_ann, 2),
            "excess_prod_minus_spot_pct": round(p_ann - s_ann, 2),
        }

    return {
        "comm_bull": reg_stats(comm_bull == True),
        "comm_bear_flat": reg_stats(comm_bull == False),
        "inflation_high": reg_stats(cpi >= CPI_HIGH_THRESHOLD),
        "inflation_low": reg_stats(cpi < CPI_HIGH_THRESHOLD),
        "risk_on": reg_stats(spy_b == True),
        "risk_off": reg_stats(spy_b == False),
    }


def make_charts(
    raw: pd.DataFrame,
    cpi_daily: pd.Series,
    results: Dict[str, dict],
    gold_strat_rets: pd.DataFrame,
) -> None:
    os.makedirs(ASSET_DIR, exist_ok=True)
    footer_txt = "Historical/Simulated Data, Not Investment Advice (模拟数据/历史数据，非投资建议) | Source: Yahoo Finance & FRED (CPIAUCSL)"

    # -------------------------------------------------------------------------
    # Chart 1: 2x3 Normalized Producer-to-Spot Ratios across 6 Categories
    # -------------------------------------------------------------------------
    fig, axes = plt.subplots(2, 3, figsize=(15, 8.2), constrained_layout=True)
    chart1_specs = [
        ("gold_gdx", "1. Precious: Gold (GDX / GLD)", COLORS["gold"]),
        ("silver_sil", "2. Precious: Silver (SIL / SLV)", COLORS["slate"]),
        ("copper_cper", "3. Industrial: Copper (COPX / CPER)", COLORS["copper"]),
        ("oil_clf", "4. Energy: Oil (XLE / CL=F WTI)", COLORS["navy"]),
        ("uranium_urnm", "5. Nuclear: Uranium (URNM / SRUUF)", COLORS["teal"]),
        ("crypto_wgmi", "6. Crypto: Bitcoin (WGMI / BTC-USD)", COLORS["crimson"]),
    ]

    for ax, (key, title, col) in zip(axes.flat, chart1_specs):
        spec = next(p for p in PAIRS if p.key == key)
        pair_df = raw[[spec.spot, spec.producer]].dropna()
        if spec.min_date:
            pair_df = pair_df.loc[spec.min_date:]
        ratio = pair_df[spec.producer] / pair_df[spec.spot]
        norm = ratio / ratio.iloc[0] * 100.0
        mean_val = float(norm.mean())
        med_val = float(norm.median())
        last_val = float(norm.iloc[-1])

        # Shade high-inflation periods (CPI YoY >= 3%)
        cpi_sub = cpi_daily.reindex(norm.index).fillna(0)
        high_inf = cpi_sub >= CPI_HIGH_THRESHOLD
        ax.fill_between(
            norm.index,
            0,
            norm.max() * 1.24,
            where=high_inf,
            color=COLORS["shade_inf"],
            alpha=0.55,
            label="CPI YoY >= 3%",
        )

        ax.plot(norm.index, norm.values, color=col, lw=1.6, label="Normalized Ratio")
        ax.axhline(mean_val, color=COLORS["navy"], ls="--", lw=1.1, alpha=0.85, label=f"Mean: {mean_val:.1f}")
        ax.axhline(100.0, color=COLORS["muted"], ls=":", lw=0.9, alpha=0.8)

        ax.set_title(title, fontsize=11, fontweight="bold", color="#1A202C", pad=6)
        ax.set_ylim(0, norm.max() * 1.24)
        ax.grid(True, color=COLORS["grid"], lw=0.6)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(axis="both", labelsize=8.5)
        ax.xaxis.set_major_locator(mdates.AutoDateLocator(minticks=4, maxticks=6))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

        # Annotate latest value cleanly inside top-right
        ax.text(
            0.98, 0.94,
            f"Start=100 ({norm.index[0].strftime('%Y-%m')})\nMean={mean_val:.1f} | Med={med_val:.1f}\nLatest={last_val:.1f}",
            transform=ax.transAxes,
            ha="right", va="top",
            fontsize=8,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor=COLORS["grid"], alpha=0.9),
        )

    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.suptitle(
        "Normalized Producer-to-Spot Ratios Across 6 Commodity Categories (Start = 100)",
        fontsize=14, fontweight="bold", color="#111827",
    )
    fig.text(0.5, -0.015, footer_txt + " | Shaded orange = US CPI YoY >= 3.0% (lagged 1m)",
             ha="center", va="top", fontsize=8.5, color="#4B5563")
    fig.savefig(os.path.join(ASSET_DIR, "producer_to_spot_ratios.png"), dpi=180, bbox_inches="tight")
    plt.close(fig)

    # -------------------------------------------------------------------------
    # Chart 2: Regime Excess Return (Producer minus Spot, Annualized %)
    # -------------------------------------------------------------------------
    regime_keys = [
        ("gold_gdx", "Gold\nGDX/GLD"),
        ("silver_sil", "Silver\nSIL/SLV"),
        ("copper_cper", "Copper\nCOPX/CPER"),
        ("oil_clf", "Oil\nXLE/WTI"),
        ("uranium_urnm", "Uranium\nURNM/SRUUF"),
        ("lithium_alb", "Lithium*\nALB/LIT"),
        ("crypto_wgmi", "BTC\nWGMI/BTC"),
    ]
    x = np.arange(len(regime_keys))
    width = 0.36

    fig, axes = plt.subplots(1, 3, figsize=(15.5, 5.2), constrained_layout=True, sharey=False)
    panels = [
        ("A. Commodity Trend (Spot vs 200D SMA)", "comm_bull", "comm_bear_flat", "Uptrend (>200D)", "Bear/Flat (<=200D)", COLORS["teal"], COLORS["crimson"]),
        ("B. Inflation Regime (US CPI YoY)", "inflation_high", "inflation_low", "High Infl. (>=3%)", "Low Infl. (<3%)", COLORS["copper"], COLORS["slate"]),
        ("C. Equity Risk Regime (SPY vs 200D SMA)", "risk_on", "risk_off", "Risk-On (SPY>200D)", "Risk-Off (SPY<=200D)", COLORS["navy"], COLORS["gold"]),
    ]

    for ax, (ptitle, k1, k2, l1, l2, c1, c2) in zip(axes, panels):
        v1 = [results[k]["regimes"][k1].get("excess_prod_minus_spot_pct", 0.0) for k, _ in regime_keys]
        v2 = [results[k]["regimes"][k2].get("excess_prod_minus_spot_pct", 0.0) for k, _ in regime_keys]
        ax.bar(x - width / 2, v1, width, label=l1, color=c1, alpha=0.9)
        ax.bar(x + width / 2, v2, width, label=l2, color=c2, alpha=0.85)
        ax.axhline(0, color="#1F2937", lw=0.9)
        ax.set_title(ptitle, fontsize=10.5, fontweight="bold", color="#1A202C")
        ax.set_xticks(x)
        ax.set_xticklabels([lbl for _, lbl in regime_keys], fontsize=7.3)
        ax.set_ylabel("Ann. Excess Return: Producer - Spot (%)", fontsize=8.5)
        ax.grid(True, axis="y", color=COLORS["grid"], lw=0.6)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.legend(fontsize=8, frameon=True, facecolor="white", edgecolor=COLORS["grid"])

    fig.suptitle(
        "Producer Equity minus Spot Annualized Excess Return by Market Regime (%)",
        fontsize=13.5, fontweight="bold", color="#111827",
    )
    fig.text(0.5, -0.02, footer_txt + " | *LIT is a battery/equity ETF, not spot lithium",
             ha="center", va="top", fontsize=8.5, color="#4B5563")
    fig.savefig(os.path.join(ASSET_DIR, "regime_excess_returns.png"), dpi=180, bbox_inches="tight")
    plt.close(fig)

    # -------------------------------------------------------------------------
    # Chart 3: Gold Dynamic Backtest Equity Curve + Drawdown + Cross-Commodity Sharpe
    # -------------------------------------------------------------------------
    fig = plt.figure(figsize=(15, 8.2), constrained_layout=True)
    gs = fig.add_gridspec(2, 2, height_ratios=[1.3, 1.0], width_ratios=[1.35, 1.0])
    ax_eq = fig.add_subplot(gs[0, 0])
    ax_dd = fig.add_subplot(gs[1, 0], sharex=ax_eq)
    ax_sh = fig.add_subplot(gs[0, 1])
    ax_mdd = fig.add_subplot(gs[1, 1])

    plot_strats = [
        ("100% Spot", "100% GLD (Spot)", COLORS["gold"], 1.9, "-"),
        ("100% Producer", "100% GDX (Miners)", COLORS["crimson"], 1.3, "--"),
        ("Static 70/30", "Static 70/30 GLD/GDX", COLORS["slate"], 1.6, "-"),
        ("Dynamic 50/50-85/15", "Dynamic 50/50 <-> 85/15", COLORS["navy"], 2.0, "-"),
        ("Dynamic 50/50-100/0", "Dynamic 50/50 <-> 100/0", COLORS["teal"], 1.6, "-."),
    ]
    for col, lbl, clr, lw, ls in plot_strats:
        eq = (1.0 + gold_strat_rets[col]).cumprod() * 100.0
        dd = (eq / eq.cummax() - 1.0) * 100.0
        ax_eq.plot(eq.index, eq.values, label=lbl, color=clr, lw=lw, ls=ls)
        ax_dd.plot(dd.index, dd.values, label=lbl, color=clr, lw=lw * 0.85, ls=ls)

    ax_eq.set_yscale("log")
    ax_eq.set_title("Gold (GLD + GDX): Historical Equity Curve (Log Scale, Base=100)", fontsize=11, fontweight="bold")
    ax_eq.set_ylabel("Portfolio Value (Log)")
    ax_eq.grid(True, color=COLORS["grid"], lw=0.6)
    ax_eq.spines["top"].set_visible(False)
    ax_eq.spines["right"].set_visible(False)
    ax_eq.legend(fontsize=8, loc="upper left", frameon=True, facecolor="white", edgecolor=COLORS["grid"])

    ax_dd.set_title("Gold (GLD + GDX): Historical Drawdown (%)", fontsize=10.5, fontweight="bold")
    ax_dd.set_ylabel("Drawdown (%)")
    ax_dd.grid(True, color=COLORS["grid"], lw=0.6)
    ax_dd.spines["top"].set_visible(False)
    ax_dd.spines["right"].set_visible(False)

    # Right panels: Cross-commodity Sharpe (Rf=0) and Max Drawdown comparison
    bt_keys = [
        ("gold_gdx", "Gold\nGLD/GDX"),
        ("silver_sil", "Silver\nSLV/SIL"),
        ("copper_cper", "Copper\nCPER/COPX"),
        ("oil_clf", "Oil\nCL=F/XLE"),
        ("uranium_urnm", "Uranium\nSRUUF/URNM"),
        ("crypto_wgmi", "BTC\nBTC/WGMI"),
    ]
    bx = np.arange(len(bt_keys))
    bw = 0.2
    comp_strats = [
        ("100% Spot", "100% Spot", COLORS["gold"]),
        ("100% Producer", "100% Producer", COLORS["crimson"]),
        ("Static 70/30", "Static 70/30", COLORS["slate"]),
        ("Dynamic 50/50-85/15", "Dynamic 50/50-85/15", COLORS["navy"]),
    ]

    for i, (sk, slbl, sclr) in enumerate(comp_strats):
        offset = (i - 1.5) * bw
        sh_vals = [results[k]["backtest"][sk]["sharpe_rf0"] for k, _ in bt_keys]
        dd_vals = [abs(results[k]["backtest"][sk]["max_dd_pct"]) for k, _ in bt_keys]
        ax_sh.bar(bx + offset, sh_vals, bw, label=slbl, color=sclr, alpha=0.9)
        ax_mdd.bar(bx + offset, dd_vals, bw, label=slbl, color=sclr, alpha=0.9)

    ax_sh.set_title("Cross-Commodity Risk-Adjusted Return (Sharpe, Rf=0)", fontsize=10.5, fontweight="bold")
    ax_sh.set_xticks(bx)
    ax_sh.set_xticklabels([lbl for _, lbl in bt_keys], fontsize=8)
    ax_sh.set_ylabel("Sharpe Ratio")
    ax_sh.axhline(0, color="#1F2937", lw=0.8)
    ax_sh.grid(True, axis="y", color=COLORS["grid"], lw=0.6)
    ax_sh.spines["top"].set_visible(False)
    ax_sh.spines["right"].set_visible(False)
    ax_sh.set_ylim(0, 0.65)
    ax_sh.legend(fontsize=7.5, ncol=2, loc="upper right", frameon=True, facecolor="white", edgecolor=COLORS["grid"])

    ax_mdd.set_title("Cross-Commodity Max Drawdown Magnitude (%)", fontsize=10.5, fontweight="bold")
    ax_mdd.set_xticks(bx)
    ax_mdd.set_xticklabels([lbl for _, lbl in bt_keys], fontsize=8)
    ax_mdd.set_ylabel("Max Drawdown (|%|)")
    ax_mdd.grid(True, axis="y", color=COLORS["grid"], lw=0.6)
    ax_mdd.spines["top"].set_visible(False)
    ax_mdd.spines["right"].set_visible(False)

    fig.suptitle(
        "Static vs. Dynamic Spot+Producer Allocation Backtest (Monthly Rebalance, 200D SMA Signal)",
        fontsize=13.5, fontweight="bold", color="#111827",
    )
    fig.text(0.5, -0.015, footer_txt, ha="center", va="top", fontsize=8.5, color="#4B5563")
    fig.savefig(os.path.join(ASSET_DIR, "dynamic_backtest_comparison.png"), dpi=180, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    os.makedirs(ASSET_DIR, exist_ok=True)
    raw, cpi_daily = fetch_market_data()
    spy_clean = raw["SPY"].dropna()
    spy_sma200 = spy_clean.rolling(SMA_WINDOW).mean()
    spy_bull = (spy_clean > spy_sma200).shift(1).reindex(raw.index, method="ffill")

    results: Dict[str, dict] = {}
    gold_strat_rets: pd.DataFrame | None = None

    for spec in PAIRS:
        pair_df = raw[[spec.spot, spec.producer]].dropna()
        if spec.min_date:
            pair_df = pair_df.loc[spec.min_date:]
        ratio = pair_df[spec.producer] / pair_df[spec.spot]
        norm = ratio / ratio.iloc[0] * 100.0

        strat_rets, bt_metrics = backtest_pair(pair_df[spec.spot], pair_df[spec.producer])
        if spec.key == "gold_gdx":
            gold_strat_rets = strat_rets

        reg = analyze_regimes(pair_df[spec.spot], pair_df[spec.producer], cpi_daily, spy_bull)

        results[spec.key] = {
            "category": spec.category,
            "label": spec.label,
            "spot": spec.spot,
            "producer": spec.producer,
            "note": spec.note,
            "start_date": str(pair_df.index[0].date()),
            "end_date": str(pair_df.index[-1].date()),
            "n_obs": int(len(pair_df)),
            "raw_ratio": {
                "mean": round(float(ratio.mean()), 4),
                "median": round(float(ratio.median()), 4),
                "min": round(float(ratio.min()), 4),
                "min_date": str(ratio.idxmin().date()),
                "max": round(float(ratio.max()), 4),
                "max_date": str(ratio.idxmax().date()),
                "latest": round(float(ratio.iloc[-1]), 4),
                "latest_vs_mean_pct": round(float((ratio.iloc[-1] / ratio.mean() - 1.0) * 100.0), 1),
            },
            "norm_ratio": {
                "mean": round(float(norm.mean()), 1),
                "median": round(float(norm.median()), 1),
                "min": round(float(norm.min()), 1),
                "max": round(float(norm.max()), 1),
                "latest": round(float(norm.iloc[-1]), 1),
            },
            "regimes": reg,
            "backtest": bt_metrics,
        }

    with open(SUMMARY_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    assert gold_strat_rets is not None
    make_charts(raw, cpi_daily, results, gold_strat_rets)
    print("DONE. Saved summary to", SUMMARY_JSON)

    # Print concise verification summary
    print("\n=== RATIO SUMMARY ===")
    for k, v in results.items():
        r = v["raw_ratio"]
        n = v["norm_ratio"]
        print(f"{k:15s} | {v['start_date']}..{v['end_date']} | raw mean={r['mean']:.4f} med={r['median']:.4f} last={r['latest']:.4f} ({r['latest_vs_mean_pct']:+.1f}%) | norm mean={n['mean']:.1f} last={n['latest']:.1f}")

    print("\n=== BACKTEST SUMMARY (Core Pairs) ===")
    for k in ["gold_gdx", "gold_gdxj", "silver_sil", "copper_cper", "oil_uso", "oil_clf", "uranium_urnm", "lithium_alb", "crypto_wgmi", "crypto_basket"]:
        bt = results[k]["backtest"]
        print(f"\n[{k}] ({results[k]['start_date']}..{results[k]['end_date']}, bt starts after 200D SMA)")
        for sname in ["100% Spot", "100% Producer", "Static 70/30", "Dynamic 50/50-85/15", "Dynamic 50/50-85/15 (Net 10bps)", "Dynamic 50/50-100/0"]:
            m = bt[sname]
            print(f"  {sname:32s}: CAGR={m['cagr_pct']:6.2f}% | Vol={m['ann_vol_pct']:5.2f}% | MaxDD={m['max_dd_pct']:7.2f}% | Sharpe={m['sharpe_rf0']:5.2f} | TO={m['ann_turnover_pct']:5.1f}%")


if __name__ == "__main__":
    main()
