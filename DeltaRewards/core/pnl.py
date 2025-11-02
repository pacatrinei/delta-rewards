from collections import defaultdict

class PnLTracker:
    """
    Tracks realized PnL by spread capture and mark-to-mid Unrealized PnL (simple).
    """
    def __init__(self):
        self.realized = 0.0
        self.unreal = defaultdict(float)  # market -> unrealized PnL (mtm)
        self.last_mid = {}                # market -> last mid for MTM

        # simple inventory cost basis tracking for YES/NO
        self.cost_yes = defaultdict(float)
        self.qty_yes = defaultdict(int)
        self.cost_no = defaultdict(float)
        self.qty_no = defaultdict(int)

    def mark_mid(self, market: str, mid: float):
        self.last_mid[market] = mid
        # Unrealized: value(YES) - value(NO) minus costs (naive; optional)
        # We keep it simple: skip continuous MTM calc; show realized + last mid only.

    def fill(self, market: str, side: str, price: float, shares: int):
        """
        If we buy YES and later sell YES, realized PnL += (sell - buy)*shares.
        We'll track cost basis per side/outcome to net out.
        """
        if side == "YES_BUY":
            self.cost_yes[market] += price * shares
            self.qty_yes[market] += shares
        elif side == "YES_SELL":
            # realize against average cost
            if self.qty_yes[market] > 0:
                avg = self.cost_yes[market] / max(1, self.qty_yes[market])
            else:
                avg = price
            self.realized += (price - avg) * shares
            self.cost_yes[market] -= avg * shares
            self.qty_yes[market] -= shares

        elif side == "NO_BUY":
            self.cost_no[market] += price * shares
            self.qty_no[market] += shares
        elif side == "NO_SELL":
            if self.qty_no[market] > 0:
                avg = self.cost_no[market] / max(1, self.qty_no[market])
            else:
                avg = price
            self.realized += (price - avg) * shares
            self.cost_no[market] -= avg * shares
            self.qty_no[market] -= shares
