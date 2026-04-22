import pandas as pd
import pandas_ta as ta
from dataclasses import dataclass
from enum import Enum


class Signal(Enum):
    BUY = "BUY"
    SELL = "SELL"
    HOLD = "HOLD"


@dataclass
class StrategyResult:
    signal: Signal
    rsi: float
    price: float
    reason: str


def analyze(df: pd.DataFrame) -> StrategyResult:
    """
    Strategy: RSI + EMA trend filter
    - BUY  when RSI < 35 and price above EMA200
    - SELL when RSI > 65 and price below EMA200
    """
    df = df.copy()
    df.ta.rsi(length=14, append=True)
    df.ta.ema(length=200, append=True)

    latest = df.iloc[-1]
    rsi = latest["RSI_14"]
    price = latest["close"]
    ema200 = latest.get("EMA_200", price)

    if rsi < 35 and price > ema200:
        return StrategyResult(Signal.BUY, rsi, price, f"RSI={rsi:.1f} oversold + above EMA200")
    elif rsi > 65 and price < ema200:
        return StrategyResult(Signal.SELL, rsi, price, f"RSI={rsi:.1f} overbought + below EMA200")
    else:
        return StrategyResult(Signal.HOLD, rsi, price, f"RSI={rsi:.1f} neutral")
