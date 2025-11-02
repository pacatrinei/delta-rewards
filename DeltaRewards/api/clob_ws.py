import asyncio
import httpx
from core.utils import log_info, log_warn
from pprint import pprint


API_URL = "https://api.polymarket.com/markets?limit=50&active=true"



async def stream_orderbook():
    """
    Debug version: fetches Gamma API response and prints one market so we can see its structure.
    """
    headers = {
        "User-Agent": "DeltaRewardsBot/1.0",
        "Accept": "application/json",
    }

    async with httpx.AsyncClient(timeout=10, headers=headers) as client:
        try:
            resp = await client.get(API_URL)
            log_info(f"HTTP status = {resp.status_code}")
            data = resp.json()
        except Exception as e:
            log_warn(f"Fetch or JSON error: {e}")
            return

        if isinstance(data, list) and data:
            log_info(f"✅ Got {len(data)} markets. Showing first one:\n")
            pprint(data[0])
        else:
            log_warn(f"Unexpected data type: {type(data)} or empty response")
            pprint(data)

        # stop here for inspection
        await asyncio.sleep(9999)
