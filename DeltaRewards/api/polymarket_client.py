import httpx
from core.utils import log_info, log_warn

BASE_URL = "https://clob.polymarket.com"

async def fetch_live_markets(limit=50):
    """Fetch currently active and tradeable markets from Polymarket CLOB"""
    url = f"{BASE_URL}/markets?limit={limit}&active=true"
    async with httpx.AsyncClient(timeout=15) as client:
        try:
            r = await client.get(url)
            r.raise_for_status()
            data = r.json()

            markets = data.get("data", [])
            if not markets:
                log_warn("No markets in response.")
                return []

            # ✅ This is the correct filter for live markets
            live = [
                m for m in markets
                if m.get("active", False)
                and not m.get("archived", False)
                and m.get("enable_order_book", True)
            ]
            log_info(f"Fetched {len(live)} markets after relaxed filter.")
            return live

        except Exception as e:
            log_warn(f"Fetch error: {e}")
            return []
