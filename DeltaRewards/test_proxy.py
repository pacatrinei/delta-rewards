import asyncio
import httpx
import inspect

API = "https://api.polymarket.com/markets?limit=3"

# 👇 replace this with a real proxy (http / https / socks5)
PROXY = "http://198.199.86.11:80"

async def test(proxy):
    headers = {"User-Agent": "DeltaRewardsBot/1.0"}
    print("Using httpx version:", httpx.__version__)

    # detect correct argument name ("proxy" vs "proxies")
    sig = inspect.signature(httpx.AsyncClient)
    kw = "proxy" if "proxy" in sig.parameters else "proxies"

    args = {kw: proxy, "timeout": 10, "headers": headers}

    try:
        async with httpx.AsyncClient(**args) as client:
            r = await client.get(API)
            print("Status:", r.status_code)
            print("Body snippet:", r.text[:400])
    except Exception as e:
        print(f"Proxy failed: {e.__class__.__name__}: {e}")

if __name__ == "__main__":
    asyncio.run(test(PROXY))
