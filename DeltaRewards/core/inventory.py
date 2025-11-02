import yaml

with open("config.yaml", "r") as f:
    CFG = yaml.safe_load(f)

MAX_INV = int(CFG["max_inventory_per_market"])

class InventoryManager:
    def __init__(self):
        # positions per market: YES and NO share counts
        self.pos = {}  # { market: {"YES": int, "NO": int} }

    def ensure(self, market: str):
        self.pos.setdefault(market, {"YES": 0, "NO": 0})

    def update(self, market: str, side: str, shares: int):
        self.ensure(market)
        self.pos[market][side] += shares

    def net(self, market: str) -> int:
        self.ensure(market)
        return self.pos[market]["YES"] - self.pos[market]["NO"]

    def too_long(self, market: str) -> bool:
        return self.net(market) > MAX_INV

    def too_short(self, market: str) -> bool:
        return self.net(market) < -MAX_INV
