# 0121 · Best Time to Buy and Sell Stock · Easy
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# Pattern: greedy

# One transaction only: buy once, sell once.
# Track the minimum price seen so far, calculate profit at each step.

# Prices = [7, 1, 5, 3, 6, 4]
# Price    Min Price    Profit    Max Profit
# ------------------------------------------
#   7          7          0           0
#   1          1          0           0
#   5          1          4           4
#   3          1          2           4
#   6          1          5           5
#   4          1          3           5
# ------------------------------------------
# Answer = 5
# Buy  = 1
# Sell = 6

class Solution:
    def maxProfit(self, prices):

        min_price = float('inf')
        max_profit = 0

        for price in prices:

            # Find the lowest buying price
            if price < min_price:
                min_price = price

            # Calculate profit if we sell today
            profit = price - min_price

            # Update maximum profit
            if profit > max_profit:
                max_profit = profit

        return max_profit


test_cases = [
    {"input": ([7, 1, 5, 3, 6, 4],), "expected": 5},
    {"input": ([7, 6, 4, 3, 1],),    "expected": 0},
    {"input": ([1, 2],),             "expected": 1},
    {"input": ([2, 4, 1],),          "expected": 2},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
