import ccxt
import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()


def get_client() -> ccxt.binance:
    client = ccxt.binance({
        "apiKey": os.getenv("BINANCE_API_KEY"),
        "secret": os.getenv("BINANCE_SECRET"),
        "options": {"defaultType": "spot"},
    })
    if os.getenv("USE_TESTNET", "true").lower() == "true":
        client.set_sandbox_mode(True)
    return client


def fetch_ohlcv(symbol: str, timeframe: str = "1h", limit: int = 100) -> pd.DataFrame:
    client = get_client()
    data = client.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
    df = pd.DataFrame(data, columns=["timestamp", "open", "high", "low", "close", "volume"])
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
    df.set_index("timestamp", inplace=True)
    return df


def get_balance(asset: str = "USDT") -> float:
    client = get_client()
    balance = client.fetch_balance()
    return balance["free"].get(asset, 0.0)


def create_market_order(symbol: str, side: str, amount: float) -> dict:
    """side: 'buy' or 'sell'"""
    client = get_client()
    return client.create_market_order(symbol, side, amount)


def get_ticker(symbol: str) -> dict:
    client = get_client()
    return client.fetch_ticker(symbol)
