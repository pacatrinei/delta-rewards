import yaml
from typing import Tuple

with open("config.yaml", "r") as f:
    CFG = yaml.safe_load(f)

SPREAD_BPS = float(CFG["spread_target_bps"])  # e.g. 200 bps -> 2.00%
SIZE = int(CFG["quote_size_shares"])
REB_BPS = float(CFG["rebalance_bias_bps"])    # skew by 0.10% etc

def compute_quotes(mid: float, inv_net: int) -> Tuple[float, float, int]:
    """
    Compute symmetric quotes around mid, then skew based on inventory:
      - if long YES (>0), nudge quotes upward (make selling easier)
      - if short YES (<0), nudge downward (make buying easier)
    """
    spread = (SPREAD_BPS / 10000.0) * mid
    bid = mid - spread / 2.0
    ask = mid + spread / 2.0

    # Inventory skew: simple linear bias in bps
    if inv_net > 0:
        # long YES -> bias up (better sell)
        ask *= (1 + REB_BPS / 10000.0)
        bid *= (1 + REB_BPS / 10000.0)
    elif inv_net < 0:
        # short YES -> bias down (better buy)
        ask *= (1 - REB_BPS / 10000.0)
        bid *= (1 - REB_BPS / 10000.0)

    # clip into (0.01, 0.99) and round to 3 decimals
    bid = round(max(0.01, min(0.99, bid)), 3)
    ask = round(max(0.01, min(0.99, ask)), 3)
    return bid, ask, SIZE
