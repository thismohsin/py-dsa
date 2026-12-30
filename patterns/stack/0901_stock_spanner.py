# 0901 · Online Stock Span · Medium
# https://leetcode.com/problems/online-stock-span/
# Pattern: stack

# Stock Spanner: for each day, count how many consecutive days (including today)
# the price was <= today's price.
# This is the distance to the Previous Greater Element (PGE).

# Index:   0     1     2     3     4     5 (Today)
# Price:  100   80    60    70    60    75
#                ^                       ^
#            PGE Wall                 Current
#
# For price 75 at index 5:
#   PGE is 80 at index 1.
#   Span = 5 - 1 = 4  (days 2, 3, 4, 5 all <= 75)

class Solution:
    def stockSpanner(self, prices):
        n = len(prices)
        result = [1] * n
        stack = []  # Stores indices of Previous Greater Elements

        for i in range(n):
            curr_price = prices[i]

            # 1. Pop smaller or equal prices
            while stack and prices[stack[-1]] <= curr_price:
                stack.pop()

            # 2. Calculate length using index difference
            pge_index = stack[-1] if stack else -1
            result[i] = i - pge_index

            # 3. Push current index
            stack.append(i)

        return result


## Using span
#  Day 1: 100
#  Day 2:  80   <-- Wall (bigger than 70)
#  Day 3:  60   <-- Smaller than 70!
#  Day 4:  70   <-- Today
# "How many days in a row (including today) was the price <= 70?"
# Day 4 (70) counts as 1 day (span = 1).
# Day 3 (60) was <= 70, so it also counts toward today's streak!
# Day 2 (80) is > 70, so the streak stops here.
# Total consecutive days <= 70 = Day 4 + Day 3 = 2 days.
#  def spanEx():
#      prices = [100, 80, 60, 70, 60, 75, 85]
#      result = []
#      stack = []
#      for curr_price in prices:
#          span = 1
#
#          while stack > 0:
#              peek_value =  stack[-1][0]
#              if curr_price <= price:
#                 span += stack.pop()[1]
#
#          stack.append((curr_price, span))
#          result.append(span)
#
#      print(result)  # Output: [1, 1, 1, 2, 1, 4, 6]


test_cases = [
    {"input": ([100, 80, 60, 70, 60, 75],),          "expected": [1, 1, 1, 2, 1, 4]},
    {"input": ([100, 80, 60, 70, 60, 75, 85],),       "expected": [1, 1, 1, 2, 1, 4, 6]},
    {"input": ([100],),                               "expected": [1]},
    {"input": ([30, 40, 50, 60],),                    "expected": [1, 2, 3, 4]},
    {"input": ([70, 70, 70],),                        "expected": [1, 2, 3]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
