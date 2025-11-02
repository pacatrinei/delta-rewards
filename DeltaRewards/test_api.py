import httpx, json

url = "https://gamma-api.polymarket.com/markets?active=true&limit=50"
r = httpx.get(url, timeout=10)
print("Status:", r.status_code)
print("Type:", type(r.json()))
print("Sample:")
print(json.dumps(r.json()[:3], indent=2))
