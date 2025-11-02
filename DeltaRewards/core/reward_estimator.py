import yaml

with open("config.yaml", "r") as f:
    CFG = yaml.safe_load(f)

REWARD_POOL_USDC = float(CFG.get("reward_pool_usdc", 3000))
MAX_SPREAD_ALLOWED = float(CFG.get("max_spread_allowed", 0.04))


class RewardAccumulator:
    """
    Tracks and estimates liquidity rewards over time for simulated LP activity.
    Compatible with older and newer versions of main.py.
    """

    def __init__(self):
        self.total_usdc = 0.0
        self.snapshots = []  # list of (market, reward_usdc)
        self.estimates = []

    def estimate_reward_score(self, best_bid, best_ask, bid_quote, ask_quote, size):
        """
        Estimate daily LP reward share in USDC for a single quote update.
        """
        actual_spread = abs(ask_quote - bid_quote)
        tightness_factor = max(0, (MAX_SPREAD_ALLOWED - actual_spread) / MAX_SPREAD_ALLOWED)

        # Reward weight based on spread tightness and quote size
        score = (tightness_factor ** 2) * size

        # Realistic scaling (normalized by 1e6)
        est_daily_usdc = (score / 1_000_000) * REWARD_POOL_USDC
        return round(est_daily_usdc, 6)

    def add(self, best_bid, best_ask, bid_quote, ask_quote, size):
        """Add to cumulative reward tracker."""
        reward = self.estimate_reward_score(best_bid, best_ask, bid_quote, ask_quote, size)
        self.total_usdc += reward
        self.estimates.append(reward)
        return reward

    # ✅ Backward-compatible alias used by main.py
    def add_snapshot(self, market, bid, ask, size):
        """Legacy helper wrapper."""
        reward = self.estimate_reward_score(bid, ask, bid, ask, size)
        self.snapshots.append((market, reward))
        self.total_usdc += reward
        return reward

    # ✅ Backward-compatible helper expected by some older main loops
    def estimate_payouts(self):
        """Return current estimated total rewards in a simple dict."""
        avg = 0 if not self.estimates else sum(self.estimates) / len(self.estimates)
        return {
            "total_usdc": round(self.total_usdc, 4),
            "avg_per_update": round(avg, 6),
            "updates": len(self.estimates),
        }

    def summary(self):
        """Return total cumulative rewards as float."""
        return round(self.total_usdc, 4)
