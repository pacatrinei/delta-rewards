import httpx, json
url = "https://gamma-api.polymarket.com/markets?limit=10&active=true"
r = httpx.get(url, timeout=15)
print("Status:", r.status_code)
print(json.dumps(r.json()[:2], indent=2))
