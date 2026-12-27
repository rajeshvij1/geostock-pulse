import json
from datetime import datetime, timezone
import yfinance as yf

with open("data.json", "r") as f:
    data = json.load(f)

for item in data.get("tickers", []):
    symbol = item["ticker"]
    try:
        t = yf.Ticker(symbol)
        hist = t.history(period="1mo")
        if hist.empty:
            continue
        close = hist["Close"]
        latest = float(close.iloc[-1])
        item["price"] = round(latest, 2)
        item["verified_anchor"] = close.index[-1].strftime("%Y-%m-%d")
        if len(close) >= 6:
            item["change_5d_pct"] = round(((latest / float(close.iloc[-6])) - 1) * 100, 1)
        if len(close) >= 16:
            item["change_15d_pct"] = round(((latest / float(close.iloc[-16])) - 1) * 100, 1)
        if len(close) >= 21:
            item["change_1m_pct"] = round(((latest / float(close.iloc[0])) - 1) * 100, 1)
    except Exception as e:
        print(f"Skipping {symbol}: {e}")

data["updated_at"] = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

with open("data.json", "w") as f:
    json.dump(data, f, indent=2)
