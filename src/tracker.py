import json
import os
from datetime import datetime

TRADES_FILE = "data/trades.json"


def _load() -> list:
    if not os.path.exists(TRADES_FILE):
        return []
    with open(TRADES_FILE) as f:
        return json.load(f)


def _save(trades: list):
    os.makedirs("data", exist_ok=True)
    with open(TRADES_FILE, "w") as f:
        json.dump(trades, f, indent=2)


def record_trade(side: str, symbol: str, price: float, amount: float, reason: str):
    trades = _load()
    trades.append({
        "time": datetime.now().isoformat(),
        "side": side,
        "symbol": symbol,
        "price": price,
        "amount": amount,
        "reason": reason,
    })
    _save(trades)


def get_pnl_summary() -> dict:
    trades = _load()
    buys = [t for t in trades if t["side"] == "buy"]
    sells = [t for t in trades if t["side"] == "sell"]

    pairs = min(len(buys), len(sells))
    wins, losses, net_pnl = 0, 0, 0.0

    for i in range(pairs):
        buy_cost = buys[i]["price"] * buys[i]["amount"]
        sell_revenue = sells[i]["price"] * sells[i]["amount"]
        pnl = sell_revenue - buy_cost
        net_pnl += pnl
        if pnl > 0:
            wins += 1
        else:
            losses += 1

    total = wins + losses
    return {
        "total_trades": len(trades),
        "wins": wins,
        "losses": losses,
        "win_rate": (wins / total * 100) if total > 0 else 0,
        "net_pnl": net_pnl,
    }
