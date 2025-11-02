import random
from typing import Dict, Tuple
import yaml
from core.utils import log_info, log_warn
from core.inventory import InventoryManager
from core.pnl import PnLTracker

with open("config.yaml", "r") as f:
    CFG = yaml.safe_load(f)

TRADE_MODE = CFG.get("trade_mode", "dry_run").lower()

class OrderManager:
    """
    Handles order logic.
    - In dry_run mode: Simulated fills (no money).
    - In real mode: placeholder for Polymarket API calls.
    """
    def __init__(self, inv: InventoryManager, pnl: PnLTracker):
        self.orders: Dict[str, Tuple[float, float, int]] = {}  # market -> (bid, ask, size)
        self.inv = inv
        self.pnl = pnl

    async def refresh_orders(self, market: str, bid: float, ask: float, size: int):
        self.orders[market] = (bid, ask, size)

        if TRADE_MODE == "dry_run":
            log_info(f"[SIM ORDER] {market}: bid={bid:.3f}, ask={ask:.3f}, size={size}")
        elif TRADE_MODE == "real":
            # In the future, replace this with authenticated POST /orders
            log_warn(f"[REAL MODE] Would place live orders for {market} (not implemented yet)")
        else:
            log_warn(f"Unknown trade_mode '{TRADE_MODE}' — skipping order placement.")

    def simulate_fills(self, market_data: Dict):
        if TRADE_MODE != "dry_run":
            return  # skip simulation in real mode

        m = market_data["market"]
        if m not in self.orders:
            return

        best_bid = market_data["best_bid"]
        best_ask = market_data["best_ask"]
        liq = float(market_data["liquidity"])
        bid, ask, size = self.orders[m]

        # Fill probability scaling
        p_buy_yes = max(0.0, (bid - (best_bid - 0.002))) * 50 * liq
        p_sell_yes = max(0.0, ((best_ask + 0.002) - ask)) * 50 * liq

        p_buy_yes = min(0.9, max(0.0, p_buy_yes))
        p_sell_yes = min(0.9, max(0.0, p_sell_yes))

        buy_fill = random.random() < p_buy_yes
        sell_fill = random.random() < p_sell_yes

        # partial fills: 25–100% when it happens
        if buy_fill:
            qty = max(1, int(size * random.uniform(0.25, 1.0)))
            self.inv.update(m, "YES", qty)
            self.pnl.fill(m, "YES_BUY", bid, qty)

        if sell_fill:
            qty = max(1, int(size * random.uniform(0.25, 1.0)))
            self.inv.update(m, "NO", qty)
            self.pnl.fill(m, "YES_SELL", ask, qty)
