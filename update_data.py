import json
import os
from datetime import datetime, timezone
from urllib.parse import quote
import feedparser
import pytz
import yfinance as yf

DATA_PATH = "data.json"

DEFAULT_TICKERS = [
    {"ticker": "NVDA", "bucket": "critical", "divergence": "High Risk / Volatility", "note": "ECMA signature suspense & export-compliance sensitivity.", "priced_in_stage": "Run-Up"},
    {"ticker": "UAMY", "bucket": "critical", "divergence": "Policy Rebound", "note": "Domestic antimony/critical-mineral beneficiary on quota crackdown.", "priced_in_stage": "Momentum"},
    {"ticker": "KLAC", "bucket": "hedge", "divergence": "Pullback / Squeeze", "note": "Wafer inspection & lithography ecosystem sensitivity.", "priced_in_stage": "Watch"},
    {"ticker": "TSLA", "bucket": "critical", "divergence": "Price Up / Policy Watch", "note": "Magnet/battery supply chain & China retaliation overhang.", "priced_in_stage": "Run-Up"},
    {"ticker": "AAPL", "bucket": "critical", "divergence": "Tariff Pass-Through", "note": "Hardware assembly & tariff exposure.", "priced_in_stage": "Verify"},
    {"ticker": "GLD", "bucket": "hedge", "divergence": "Macro Hedge", "note": "Safe-haven demand during truce brinkmanship.", "priced_in_stage": "Base"},
    {"ticker": "UCO", "bucket": "hedge", "divergence": "2x Leveraged Swing", "note": "High volatility drag; reacts to energy/sanctions shocks.", "priced_in_stage": "Event-Driven"},
    {"ticker": "VOO", "bucket": "index", "divergence": "Core Spillover", "note": "Mega-cap tech concentration overlaps with SPY.", "priced_in_stage": "Core / Neutral"},
    {"ticker": "SPY", "bucket": "index", "divergence": "Core Spillover", "note": "Broad index benchmark.", "priced_in_stage": "Core / Neutral"},
]

FEED_QUERIES = {
    "rare_earths": "rare earth export controls China quotas",
    "semiconductors": "US China semiconductor export controls chips",
    "tariffs_truce": "US China trade truce tariffs",
}


def load_existing_data() -> dict:
    if not os.path.exists(DATA_PATH):
        return {}
    try:
        with open(DATA_PATH, "r", encoding="utf-8") as f:
            raw = f.read().strip()
        if not raw:
            return {}
        decoder = json.JSONDecoder()
        obj, _ = decoder.raw_decode(raw)
        return obj if isinstance(obj, dict) else {}
    except Exception:
        return {}


def pct_change(closes, days_back: int):
    if len(closes) <= days_back:
        return None
    start = closes[-(days_back + 1)]
    end = closes[-1]
    if not start:
        return None
    return round(((end - start) / start) * 100.0, 1)


def fetch_quotes(existing_tickers: list) -> list:
    by_sym = {t.get("ticker"): t for t in existing_tickers if isinstance(t, dict) and t.get("ticker")}
    merged = []
    for meta in DEFAULT_TICKERS:
        sym = meta["ticker"]
        prev = dict(by_sym.get(sym, {}))
        row = {
            "ticker": sym,
            "bucket": prev.get("bucket", meta["bucket"]),
            "verified_anchor": prev.get("verified_anchor", "2026-12-24"),
            "price": prev.get("price"),
            "change_5d_pct": prev.get("change_5d_pct"),
            "change_15d_pct": prev.get("change_15d_pct"),
            "change_1m_pct": prev.get("change_1m_pct"),
            "divergence": prev.get("divergence", meta["divergence"]),
            "note": prev.get("note", meta["note"]),
            "priced_in_stage": prev.get("priced_in_stage", meta["priced_in_stage"]),
            "sparkline_5d": prev.get("sparkline_5d", []),
        }
        try:
            hist = yf.Ticker(sym).history(period="2mo", interval="1d")
            if hist is not None and not hist.empty and "Close" in hist:
                closes = [float(x) for x in hist["Close"].dropna().tolist()]
                if closes:
                    row["price"] = round(closes[-1], 2)
                    row["verified_anchor"] = hist.index[-1].strftime("%Y-%m-%d")
                    c5 = pct_change(closes, 5)
                    c15 = pct_change(closes, 15)
                    c1m = pct_change(closes, 21)
                    if c5 is not None:
                        row["change_5d_pct"] = c5
                    if c15 is not None:
                        row["change_15d_pct"] = c15
                    if c1m is not None:
                        row["change_1m_pct"] = c1m
                    row["sparkline_5d"] = [round(x, 2) for x in closes[-5:]]
        except Exception:
            pass
        merged.append(row)
    return merged


def fetch_news(existing_news: dict) -> dict:
    ticker_map = {
        "rare_earths": ["MP", "USAR", "CRML", "UUUU", "UAMY", "SLI", "LAC"],
        "semiconductors": ["NVDA", "AMD", "AVGO", "ASML", "KLAC"],
        "tariffs_truce": ["TSLA", "AAPL", "VOO", "SPY"],
    }
    impact_map = {
        "rare_earths": "Supply tightening / retaliation risk — potential tailwind for ex-China miners, cost headwind for EV/defense.",
        "semiconductors": "Licensing, hardware-restriction, and allied-alignment friction for AI accelerators and lithography.",
        "tariffs_truce": "Broad index volatility and China-exposed hardware, EV, defense, and shipping sensitivity.",
    }
    out = {}
    for bucket, query in FEED_QUERIES.items():
        url = f"https://news.google.com/rss/search?q={quote(query)}&hl=en-US&gl=US&ceid=US:en"
        items = []
        try:
            parsed = feedparser.parse(url)
            for entry in (parsed.entries or [])[:4]:
                title = (entry.get("title") or "").strip()
                link = (entry.get("link") or "").strip()
                pub = (entry.get("published") or "").strip()
                src = "Google News"
                if hasattr(entry, "source") and isinstance(entry.source, dict):
                    src = entry.source.get("title") or src
                elif " - " in title:
                    src = title.rsplit(" - ", 1)[-1].strip() or src
                if title and link:
                    items.append({
                        "title": title,
                        "source": src,
                        "published": pub,
                        "url": link,
                        "severity": "red" if bucket != "tariffs_truce" else "amber",
                        "affected_tickers": ticker_map[bucket],
                        "stock_impact": impact_map[bucket],
                    })
        except Exception:
            pass
        if items:
            out[bucket] = items
        elif isinstance(existing_news.get(bucket), list) and existing_news[bucket]:
            out[bucket] = existing_news[bucket]
        else:
            out[bucket] = []
    return out


def main():
    existing = load_existing_data()
    now_utc = datetime.now(timezone.utc)
    now_pst = now_utc.astimezone(pytz.timezone("America/Los_Angeles"))

    tickers = fetch_quotes(existing.get("tickers") if isinstance(existing.get("tickers"), list) else [])
    news_events = fetch_news(existing.get("news_events") if isinstance(existing.get("news_events"), dict) else {})

    lead = existing.get("lead_headline") if isinstance(existing.get("lead_headline"), dict) else {}
    for bucket in ("rare_earths", "semiconductors", "tariffs_truce"):
        if news_events.get(bucket):
            top = news_events[bucket][0]
            lead = {
                "status": "LIVE ALERT",
                "title": top["title"],
                "severity": top["severity"],
                "source": top["source"],
                "url": top["url"],
                "affected_tickers": top["affected_tickers"],
                "stock_impact": top["stock_impact"],
            }
            break

    payload = {
        "updated_at": now_utc.isoformat(),
        "updated_at_pst": now_pst.strftime("%b %d, %Y · %I:%M:%S %p PST"),
        "alert_schedule": "Every 10m (Cron)",
        "lead_headline": lead,
        "cliffs": existing.get("cliffs") or [
            {"date": "2027-01-01", "label": "Pentagon magnet sourcing rules & waiver scrutiny", "tier": "high"},
            {"date": "2027-01-10", "label": "U.S.-China trade truce / rare-earth suspension check", "tier": "critical"},
            {"date": "2027-01-27", "label": "Antimony, gallium & germanium pause expiration", "tier": "high"},
            {"date": "2027-02-09", "label": "Section 232 drone-component tariff step-up", "tier": "watch"},
        ],
        "leverage_baseline": existing.get("leverage_baseline") or {
            "refined_rare_earth_share_pct": 91,
            "sintered_magnet_share_pct": 94,
            "primary_channel": "licensing delays & targeted industrial fines",
        },
        "tickers": tickers,
        "news_events": news_events,
    }

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
