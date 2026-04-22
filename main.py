import time
import logging
import os
from dotenv import load_dotenv

from src.exchange.binance_client import fetch_ohlcv, create_market_order, get_balance
from src.strategy.rsi_strategy import analyze, Signal
from src.tracker import record_trade
from src.line.notify import send_message

load_dotenv()
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/bot.log"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)

SYMBOL = os.getenv("SYMBOL", "BTC/USDT")
TIMEFRAME = os.getenv("TIMEFRAME", "1h")
TRADE_AMOUNT_USDT = float(os.getenv("TRADE_AMOUNT_USDT", "10"))
CHECK_INTERVAL = 60  # วินาที


def run():
    logger.info(f"Bot เริ่มทำงาน | {SYMBOL} | {TIMEFRAME}")
    send_message(f"🚀 Bot เริ่มทำงาน\nSymbol: {SYMBOL} | Timeframe: {TIMEFRAME}")

    while True:
        try:
            df = fetch_ohlcv(SYMBOL, TIMEFRAME, limit=250)
            result = analyze(df)
            logger.info(f"Signal: {result.signal.value} | {result.reason}")

            if result.signal == Signal.BUY:
                usdt_balance = get_balance("USDT")
                if usdt_balance >= TRADE_AMOUNT_USDT:
                    amount_btc = TRADE_AMOUNT_USDT / result.price
                    create_market_order(SYMBOL, "buy", amount_btc)
                    record_trade("buy", SYMBOL, result.price, amount_btc, result.reason)
                    msg = (
                        f"🟢 BUY {SYMBOL}\n"
                        f"Price: ${result.price:,.2f}\n"
                        f"Amount: {amount_btc:.6f} BTC\n"
                        f"Reason: {result.reason}"
                    )
                    logger.info(msg)
                    send_message(msg)
                else:
                    logger.info(f"BUY signal แต่ USDT ไม่พอ ({usdt_balance:.2f})")

            elif result.signal == Signal.SELL:
                btc_balance = get_balance("BTC")
                min_btc = TRADE_AMOUNT_USDT / result.price
                if btc_balance >= min_btc:
                    create_market_order(SYMBOL, "sell", btc_balance)
                    record_trade("sell", SYMBOL, result.price, btc_balance, result.reason)
                    msg = (
                        f"🔴 SELL {SYMBOL}\n"
                        f"Price: ${result.price:,.2f}\n"
                        f"Amount: {btc_balance:.6f} BTC\n"
                        f"Reason: {result.reason}"
                    )
                    logger.info(msg)
                    send_message(msg)
                else:
                    logger.info(f"SELL signal แต่ BTC ไม่พอ ({btc_balance:.6f})")

        except Exception as e:
            logger.error(f"Error: {e}")
            send_message(f"⚠️ Bot Error: {e}")

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    run()
