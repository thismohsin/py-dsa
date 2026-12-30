# 0122 · Best Time to Buy and Sell Stock II · Medium
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/
# Pattern: greedy

# Multiple transactions allowed: buy at every valley, sell at every peak.

# prices = [100, 180, 260, 310, 40, 535, 695]
# Output: 865
# 100 → 180 → 260 → 310
#       +80    +80    +50

# 40 → 535 → 695
#      +495   +160

# Total = 80 + 80 + 50 + 495 + 160
#       = 865

# When prices are going down, wait. Don't buy yet
# When prices reach a low point and start increasing, BUY.
# Keep holding while prices increase.
# When prices stop increasing and start decreasing, SELL.

# Buy at the valley and sell at the peak.

class Solution:
    def maxProfit(self, prices):

        profit = 0
        n = len(prices)

        i = 0

        while i < n - 1:

            # Step 1: Find the lowest price (BUY)
            # Find where the price stops falling.
            while i < n - 1 and prices[i] >= prices[i + 1]:
                i += 1

            buy = i

            # No more days available to sell
            if buy == n - 1:
                break

            # Step 2: Find the highest price (SELL)
            # Find where the price stops rising.
            while i < n - 1 and prices[i] <= prices[i + 1]:
                i += 1

            sell = i

            # Step 3: Calculate profit
            profit += prices[sell] - prices[buy]

        return profit


test_cases = [
    {"input": ([100, 180, 260, 310, 40, 535, 695],), "expected": 865},
    {"input": ([7, 1, 5, 3, 6, 4],),                 "expected": 7},
    {"input": ([1, 2, 3, 4, 5],),                    "expected": 4},
    {"input": ([7, 6, 4, 3, 1],),                    "expected": 0},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
