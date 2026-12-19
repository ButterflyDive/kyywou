# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Daily backtester, metrics and HTML reports."""

from .engine import (
    Backtester,
    BacktestResult,
    OpenFill,
    fill_at_open,
    market_before_open,
    realistic_cost_bps,
    volume_cap_shares,
)
from .metrics import summarize

__all__ = ["Backtester", "BacktestResult", "OpenFill", "fill_at_open", "market_before_open", "realistic_cost_bps",
           "summarize", "volume_cap_shares"]
