import asyncio
from api.polymarket_client import fetch_live_markets
from api.orderbook import fetch_orderbook
from core.utils import log_info, log_warn

async def main():
    log_info("🚀 Starting Liquidity Provision Bot (DRY-RUN mode)")
    markets = await fetch_live_markets(limit=25)

    if not markets:
        log_warn("⚠️ No live markets found.")
        return

    # Print top 5 live markets with order books
    for m in markets[:5]:
        question = m.get("question", "Unknown")
        tokens = m.get("tokens", [])
        log_info(f"📊 {question}")

        for t in tokens[:2]:  # check YES/NO
            token_id = t.get("token_id")
            if token_id:
                await fetch_orderbook(token_id)
        await asyncio.sleep(1)

if __name__ == "__main__":
    asyncio.run(main())
