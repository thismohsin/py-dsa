# 0860 · Lemonade Change · Easy
# https://leetcode.com/problems/lemonade-change/
# Pattern: greedy

# LC 860 – Lemonade Change: What is the question asking?
# Imagine you are selling lemonade.
# Each lemonade costs $5.
# Customers come one by one.
# They can pay using $5, $10, or $20 bills.
# You must give the correct change to every customer.
# Initially, you have zero money in your cash register.

# Bills = [5, 5, 10, 10, 20]

# Customer   Pays   Change   Action             $5 Count   $10 Count
# ------------------------------------------------------------------
#    1        $5      $0     Keep $5               1          0
#    2        $5      $0     Keep $5               2          0
#    3       $10      $5     Give one $5           1          1
#    4       $10      $5     Give one $5           0          2
#    5       $20     $15     Cannot give change    0          2
# ------------------------------------------------------------------

# Result = FALSE

# Why?
# Customer 5 needs $15 change.
# Available: $10 + $10
# Required:  $10 + $5 OR $5 + $5 + $5

# We have no $5 bills!

class Solution:
    def lemonadeChange(self, bills):

        five = 0       # Count of $5 bills
        ten = 0        # Count of $10 bills

        for bill in bills:

            # Customer pays $5
            # No change needed, just keep the $5
            if bill == 5:
                five += 1

            # Customer pays $10
            # Give one $5 as change
            elif bill == 10:

                if five >= 1:
                    five -= 1
                    ten += 1
                else:
                    return False  # Cannot give $5 change

            # Customer pays $20
            # Need to give $15 change
            else:

                # Option 1: Give one $10 + one $5
                # Prefer this to save $5 bills
                if ten >= 1 and five >= 1:
                    ten -= 1
                    five -= 1

                # Option 2: Give three $5 bills
                elif five >= 3:
                    five -= 3

                # Not enough change available
                else:
                    return False

        # Successfully served every customer
        return True


test_cases = [
    {"input": ([5, 5, 10, 10, 20],),       "expected": False},
    {"input": ([5, 5, 5, 10, 20],),        "expected": True},
    {"input": ([5, 5, 10],),               "expected": True},
    {"input": ([10, 10],),                 "expected": False},
    {"input": ([5, 5, 5, 5, 20, 20, 20],), "expected": False},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
