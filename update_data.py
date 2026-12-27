import json
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import yfinance as yf

FEEDS = {
    "rare_earths": 'China "rare earth" OR "MIIT" OR "magnet" OR "gallium" OR "germanium" when:3d',
    "semiconductors": '"S. 6088" OR "ECMA" OR "export control" semiconductor China when:3d',
    "tariffs_truce": 'US China tariff OR "trade truce" OR "Section 301" OR "MOFCOM" when:3d',
}

IMPACT_RULES = [
    {
        "keywords": ["rare earth", "miit", "magnet", "gallium", "germanium", "dysprosium", "terbium", "quota"],
        "tickers": ["MP", "USAR", "CRML", "UUUU", "SLI", "LAC"],
        "impact": "Supply tightening / retaliation risk — potential tailwind for ex-China miners, cost headwind for EV/defense.",
        "severity": "red",
    },
    {
        "keywords": ["s. 6088", "ecma", "ai chip", "blackwell", "h200", "export control", "nvidia", "asml"],
        "tickers": ["NVDA", "AMD", "AVGO", "ASML"],
        "impact": "Licensing, hardware-restriction, and allied-alignment friction for AI accelerators and lithography.",
        "severity": "red",
    },
    {
        "keywords": ["tariff", "truce", "section 301", "mofcom", "trade war", "retaliat"],
        "tickers": ["TSLA", "AAPL", "LMT", "ZIM"],
        "impact": "Broad index volatility and China-exposed hardware, EV, defense, and shipping sensitivity.",
        "severity": "amber",
    },
]


def tag_stock_impact(title: str):
    low = title.lower()
    for rule in IMPACT_RULES:
        if any(k in low for k in rule["keywords"]):
            return rule["tickers"], rule["impact"], rule["severity"]
    return [], "General macro/policy headline — monitor secondary spillover.", "amber"


def fetch_rss_items(query: str, limit: int = 5):
    encoded = urllib.parse.quote(query, safe="")
    url = f"https://news.google.com/rss/search?q={encoded}&hl=en-US&gl=US&ceid=US:en"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    items = []
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            root = ET.fromstring(resp.read())
        for item in root.iter("item"):
            title = (item.findtext("title") or "").strip()
            link = (item.findtext("link") or "").strip()
            pub_date = (item.findtext("pubDate") or "").strip()
            source_el = item.find("source")
            source = source_el.text.strip() if source_el is not None and source_el.text else "News"
            if not title:
                continue
            tickers, impact, severity = tag_stock_impact(title)
            if any(k in title.lower() for k in ["ban", "crackdown", "fine", "curb", "sanction", "probe"]):
                severity = "red"
            items.append({
                "title": title,
                "source": source,
                "published": pub_date,
                "url": link,
                "severity": severity,
                "affected_tickers": tickers,
                "stock_impact": impact,
            })
            if len(items) >= limit:
                break
    except Exception as e:
        print(f"RSS error for '{query}': {e}")
    return items


with open("data.json", "r") as f:
    data = json.load(f)

for item in data.get("tickers", []):
    symbol = item["ticker"]
    try:
        t = yf.Ticker(symbol)
        hist = t.history(period="1mo")
        if hist.empty:
            continue
        close = hist["Close"].dropna()
        if close.empty:
            continue
        latest = float(close.iloc[-1])
        item["price"] = round(latest, 2)
        item["verified_anchor"] = close.index[-1].strftime("%Y-%m-%d")
        if len(close) >= 5:
            item["sparkline_5d"] = [round(float(x), 2) for x in close.iloc[-5:]]
        if len(close) >= 6:
            item["change_5d_pct"] = round(((latest / float(close.iloc[-6])) - 1) * 100, 1)
        if len(close) >= 16:
            item["change_15d_pct"] = round(((latest / float(close.iloc[-16])) - 1) * 100, 1)
        if len(close) >= 21:
            item["change_1m_pct"] = round(((latest / float(close.iloc[0])) - 1) * 100, 1)
    except Exception as e:
        print(f"Skipping {symbol}: {e}")

all_events = {}
for category, query in FEEDS.items():
    fetched = fetch_rss_items(query, limit=5)
    if fetched:
        all_events[category] = fetched
    elif category in data.get("news_events", {}):
        all_events[category] = data["news_events"][category]

if all_events:
    data["news_events"] = all_events
    combined = [entry for group in all_events.values() for entry in group]
    red_items = [entry for entry in combined if entry["severity"] == "red"]
    top = red_items[0] if red_items else (combined[0] if combined else None)
    if top:
        data["lead_headline"] = {
            "status": "LIVE ALERT" if top["severity"] == "red" else "MONITORING",
            "title": top["title"],
            "severity": top["severity"],
            "source": top["source"],
            "url": top["url"],
            "affected_tickers": top["affected_tickers"],
            "stock_impact": top["stock_impact"],
        }

now_utc = datetime.now(timezone.utc)
now_pt = now_utc.astimezone(ZoneInfo("America/Los_Angeles"))
data["updated_at"] = now_utc.isoformat(timespec="seconds")
data["updated_at_pst"] = now_pt.strftime("%b %d, %Y · %I:%M:%S %p %Z")

with open("data.json", "w") as f:
    json.dump(data, f, indent=2)
