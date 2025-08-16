import os
from binance.client import Client
from binance.enums import *
import pandas as pd
import time

# Ambil API Key dari Environment (Render akan isi nanti)
api_key = os.getenv("BINANCE_API_KEY")
api_secret = os.getenv("BINANCE_API_SECRET")

client = Client(api_key, api_secret)

PAIR_LIST = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT"]  # contoh top pair

def get_klines(symbol, interval="15m", limit=100):
    return client.get_klines(symbol=symbol, interval=interval, limit=limit)

def strategy(symbol):
    data = get_klines(symbol)
    df = pd.DataFrame(data, columns=[
        "timestamp", "open", "high", "low", "close", "volume",
        "close_time", "qav", "trades", "tbbav", "tbqav", "ignore"
    ])
    df["close"] = df["close"].astype(float)

    # Strategi sederhana: MA Cross contoh
    df["MA10"] = df["close"].rolling(10).mean()
    df["MA20"] = df["close"].rolling(20).mean()

    if df["MA10"].iloc[-2] < df["MA20"].iloc[-2] and df["MA10"].iloc[-1] > df["MA20"].iloc[-1]:
        print(f"BUY signal for {symbol}")
    elif df["MA10"].iloc[-2] > df["MA20"].iloc[-2] and df["MA10"].iloc[-1] < df["MA20"].iloc[-1]:
        print(f"SELL signal for {symbol}")

def run_bot():
    while True:
        for pair in PAIR_LIST:
            strategy(pair)
        time.sleep(60)

if __name__ == "__main__":
    run_bot()
