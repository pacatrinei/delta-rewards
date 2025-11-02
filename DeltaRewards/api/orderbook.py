import httpx
from core.utils import log_info, log_warn

BASE_URL = "https://clob.polymarket.com"

async def fetch_orderbook(token_id: str):
    """Fetch the live orderbook for a given token (YES/NO side)."""
    url = f"{BASE_URL}/book?token_id={token_id}"
    async with httpx.AsyncClient(timeout=10) as client:
        try:
            r = await client.get(url)
            r.raise_for_status()
            data = r.json()
            bids = data.get("bids", [])
            asks = data.get("asks", [])
            if bids and asks:
                best_bid = float(bids[0]["price"])
                best_ask = float(asks[0]["price"])
                spread = best_ask - best_bid
                log_info(f"🟢 {token_id[:6]} | bid={best_bid:.3f} ask={best_ask:.3f} spread={spread:.3f}")
                return {"bid": best_bid, "ask": best_ask, "spread": spread}
            else:
                return None
        except Exception as e:
            log_warn(f"Orderbook error: {e}")
            return None
