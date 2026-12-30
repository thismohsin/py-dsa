# # Possible answers:

# # 1   2   3   4   5   6   7   8   9
# # N   N   N   Y   Y   Y   Y   Y   Y
# #             ^
# #        Minimum feasible answer

# # Brute
# # for answer in range(min_answer, max_answer + 1):

# #     if is_possible(answer):
# #         return answer

# # BinSearch
# # while left <= right:

# #     mid = (left + right) // 2

# #     if is_feasible(mid):
# #         right = mid - 1
# #     else:
# #         left = mid + 1

# # return left


# ###
# books = [10, 20, 30, 40]
# students = 2
# Every student must receive books.

# Books must be allocated in contiguous order.
# A book cannot be split.
# We want to minimize the maximum pages assigned to any student.
# each student should recieve book

# ## Find the minimum possible maximum pages assigned to one student.
# The largest individual book has 40 pages.
# One student could receive all the books: 10 + 20 + 30 + 40 = 100 pages

### compare cocobanan with this
# books = [10, 20, 30, 40]
# students = 2
# We are searching for the minimum possible value of the maximum pages assigned to a student.
# Can our answer be 30?
# Why Because one book itself has 40 pages. We cannot split a book between students.
# BookPages constraint
# Minimum(Largest book cannot be divided)...Maximum(One student gets everything)
# CocoBanana constraint
# Minimum(positive eating speed) ...Maximum(Finish largest pile in one hour)

# Determine search space -- it is after 40
# 1. Why can't the answer be less than 40?
# if u choose any less then max(books) will result in splitting book which is not allowed.and
# So 100 is a guaranteed upper bound (assuming at least one student).
# Possible maximum pages:

#   1 ........ 39 | 40 ................. 100
#   IMPOSSIBLE    | VALID SEARCH SPACE
#                 |
#               START

# def allocate_books(books, students):

#     left = max(books)
#     right = sum(books)

#     for max_pages in range(left, right + 1):

#         if is_feasible(books, students, max_pages):
#             return max_pages

# Suppose we choose a candidate answer:
# max_pages = 70
# Can we allocate all books to 2 students, such that neither student gets more than 70 pages?
# Books = [10, 20, 30, 40]
# S1 = 10 + 20 + 30 (stop adding next element will exceed threshold)= 60
# S2 = 40
# 60+40 = 100 max pages done amongst 2 students

# Try different candidate
# Candidate = 40
# Student 1: [10, 20] = 30
# Student 2: [30]     = 30
# Student 3: [40]     = 40
# Students needed = 3 not acceptable


# Maximum pages:  40  50  60  70  80  90  100 //we taking round number for easy understanding
# Feasible:        N   N   Y   Y   Y   Y    Y
#                            ^
#                       First YES


# ---- LOGIC
# Books: [10, 20, 30, 40]

# Student 1:
#           10 → 30 → 60
#           +10 +20 +30
# Next book = 40
# 60 + 40 = 100 > 60
# Move to Student 2:
# Student 2:       40
# Final:
# Student 1 = 60
# Student 2 = 40
# Total students = 2
# ----------

# fail case
# books = [10, 20, 30, 40]
# students = 2
# max_pages = 50

# s1 = 10,20 why s2 came in because of max 50 constraint check
# s2 = 30
# s3 = 40

# def is_feasible(books, students, max_pages):

#     students_needed = 1
#     current_pages = 0

#     for book in books:

#         pages_if_added = current_pages + book

#         if pages_if_added <= max_pages:

#             current_pages = pages_if_added

#         else:

#             students_needed = students_needed + 1

#             current_pages = book

#     is_possible = students_needed <= students

#     return is_possible


# putting everything together CRUDE
# def allocate_books(books, students):

#     left = max(books)
#     right = sum(books)

#     for max_pages in range(left, right + 1):

#         if is_possible(books, students, max_pages):
#             return max_pages


def is_possible(books, max_students, try_pages):

    students_needed = 1
    current_pages = 0

    for book in books:

        pages_if_added = current_pages + book

        if pages_if_added <= try_pages:

            current_pages = pages_if_added

        else:

            students_needed = students_needed + 1

            current_pages = book

    is_possible = students_needed <= max_students

    return is_possible


def allocate_books_binary(books, students):

    left = max(books)
    right = sum(books)

    while left <= right:

        mid = (left + right) // 2

        if is_possible(books, students, mid):

            right = mid - 1

        else:

            left = mid + 1

    return left


###################################
# Capacity To Ship Packages Within D Days

# weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# days = 5

# limit_days=5
# capacity[1...10...55] #55 sum of weight
#         [N....Y...Y]
# sum_weight=55

# test_capacity=15
# valid case move right to mid to find best Y 10...15
# you can say 10 may work may result in split so try

def is_feasible_ship(weights, maxDays, test_capacity):
    days = 1
    current_load = 0
    for weight in range(weights):
        weight_if_added_to_capacity = current_load + weight
        if weight_if_added_to_capacity > test_capacity:
            current_load += weight
        else:
            days = days + 1
            current_load = weight

    is_feasible = days <= maxDays

    return is_feasible


# 0278 · First Bad Version · Easy
# https://leetcode.com/problems/first-bad-version/
# Pattern: binary_search
#
# The array is divided into exactly two parts: [F F F T T T T]
# Only two cases: isBadVersion(mid) is True or False.
# Find the FIRST True (first bad version).
#
# INPUT:
#   n = 7  (Total versions: 1 to 7)
#   Hidden bug starts at: 4
#
#   Versions:   [ 1 ]   [ 2 ]   [ 3 ]   [ 4 ]   [ 5 ]   [ 6 ]   [ 7 ]
#   App Status:  Good    Good    Good   BROKEN  BROKEN  BROKEN  BROKEN
#   API Result:  False   False   False   True    True    True    True
#                                         ^
#                                         |
#                               firstBadVersion(7) finds this!
#
# OUTPUT: 4
#
# BINARY SEARCH LOGIC (only 2 cases):
#   isBadVersion(mid) == True  -> bookmark ans, search LEFT  (might be earlier)
#   isBadVersion(mid) == False -> search RIGHT               (bug is newer)


# Suppose Version 4 is the secret version where the bug was introduced
FIRST_BAD = 4


# LAYER 1: The API / Feasible check
def isBadVersion(version):
    return version >= FIRST_BAD   # False for 1,2,3 | True for 4,5,6,7


# LAYER 2: Binary Search to find the First True
def firstBadVersion(n):
    left = 1
    right = n
    ans = n

    while left <= right:
        mid = left + (right - left) // 2

        #[1 2 3 4 5 6 7]
        #[F F F T T T T]
        # there are only two part or condition T or F
        if isBadVersion(mid):    # Login button is broken in this version!
                                 # array in two parts only T or F, here true [4 5 6 7] as bad version
            ans = mid            # store ans we may be on 6 so look for first T but if we on 4 already then - better store best answer we know so far
                                 # Bookmark it
            right = mid - 1      # Check older versions to find who broke it first keep searching for first T [4 in 4 5 6 7]
        else:                    # Login button works fine here!
            left = mid + 1       # Bug must have been introduced in a newer version #keep searching

    return ans



# -- Milestone 0
# Imagine you have 10 workers who need to complete 100 tasks.

# You want to find the minimum number of days required if every worker can complete a certain number of tasks per day.

# monotonic
# Days:       1   2   3   4   5   6   7   8
# Possible:   N   N   N   Y   Y   Y   Y   Y
#                          ^
#                     First YES

# Every worker does 4 task per day
# we have 10 worker an 4 task per day = 40task per day
# 40task/day * xDays = 100 task = 3+days

# ############
# -- Milestone 1
# piles = [3, 6, 7, 11]
# We need to find the minimum eating speed k such that all bananas can be eaten within 8 hours.
# number of bananas [1...11] u can use binary search and find out what value meets our requirement speed

# assuming we have to eat at speed 3 bananas per hour
# total banana = 3+6+7+11 = 27
# 3banana/hour * total 8hour = 24 banana -- we want to finish 27 banana not meeting requirement NO
# 4banan/hour * total 8hour = 32 banana -- we finish 27 and have capacity -- meet requirement YES
# 5banana/hour * total 8hour = 40 banana -- we finish 27 and have capacity -- meet requirement YES

# Answer is 4 because it is minimum banana/day

# max_hour_finish_banana = 8 #constraint hour finish eating banana
# total_bananas=27 # sum of all bananas in piles
# for (banana_per_hour = 1 to piles[len(piles)-1])
# 		banana_per_hour * 8 > total_bananas
# 		return banan_per_hour #decimal, split in piles - not answer


# -- Milestone 2
# why this is NOT right answer
# Constraint -- Each hour, we can eat from only one pile. and pile may or may not have exact 4
# then your assumption avg wont work because now u expecting to eat from other pile which fails constraint

# Example 3bph or 3b/h

# Piles = [3, 6, 7, 11]

# Pile 3  → 1 hour 3b/(3bph)=0R 0 remainder accpetable
# Pile 6  → 2 hours 6b/3bph=0R  0 remiander acceptable
# Pile 7  → 3 hours 7b/3bph=1R  +ive Remainder need 1 more
# Pile 11 → 4 hours 11b/3bph=2R +ive remainder need 1 more
#          ---------
# Total   → 10 hours -- No

# Example 4b/h


# Piles = [3, 6, 7, 11]

# Pile 3  → 1 hour 3b/4bph= -1R negative remainder acceptable
# Pile 6  → 2 hours 6b/4bph= 1R positive remaiinder need 1 more
# Pile 7  → 2 hours 7b/4bph= 3R positive remaiinder need 1 more
# Pile 11 → 3 hours 11/4bph= 3R positive remaiinder need 1 more
#          ---------
# Total   → 8 hours = YES

# ####
# max_hour_finish_banana = 8 #constraint hour finish eating banana
# total_bananas=27 # sum of all bananas in piles

# eat_speed = 0
# for (bananas_in_pile_per_hour = 1 to piles[len(piles)-1])
# 		for(pile:piles)
# 			remainder_banana = pile/bananas_in_pile_per_hour
# 			remainder_banana > 0
# 			  remainder_banana + 1
# 			eat_speed = eat_banana + remainder_banana
# 			if eat_speed >= max_hour_finish_banana
# 				return eat_speed

###
# -- Milestone 3
# There are two issues:
    # You're using division instead of calculating the integer quotient and remainder.
    # You're adding 1 to the remainder instead of calculating the number of hours.
# speed = dist/time
# bananas_in_pile[3 6 7 11]
# bananas_in_pile_per_hour [1..11]
# time = dist/speed
# banana_eat_speed_hour (?) = bananas_in_pile / bananas_in_pile_per_hour
# Pile = 11 bananas
# Speed = 4 bananas/hour
# Time = 11 / 4 = 2.75 hours # Still remainder > 0 then + 1
# you can avoid remainder logic
# by
# banana_eat_speed_hour = bananas_in_pile + bananas_in_pile_per_hour - 1 / bananas_in_pile_per_hour

####
# -- Milestone 4
#Brute

## REMIANDER LOGIC ***
#piles = [3, 6, 7, 11]
# max_hours = 8

# for speed in range(1, max(piles) + 1):

#     total_hours = 0

#     for pile in piles:

#         hours = pile // speed
#         remainder = pile % speed

#         if remainder > 0:
#             hours += 1

#         total_hours += hours

#     if total_hours <= max_hours:
#         print("Minimum speed:", speed)
#         break


## TRICK LOGIC
#piles = [3, 6, 7, 11]
# max_hours = 8

# for speed in range(1, max(piles) + 1):

#     total_hours = 0

#     for pile in piles:
#         hours = (pile + speed - 1) // speed (trick of speed - 1 in Nr)
#         total_hours += hours

#     if total_hours <= max_hours:
#         print("Minimum speed:", speed)
#         break

# -- Milestone 5
#-- Bin Search

# Speed:       1  2  3  4  5  6  7  8  9 10 11
# Possible:    N  N  N  Y  Y  Y  Y  Y  Y  Y  Y
#                      ^
#                  First YES
def banana_eat_speed_per_hour():
    piles = [3, 6, 7, 11]
    max_hours = 8 # kis pile mein max banana
    left = 1
    right = max(piles) # intuition max pile will ensure all banana is eaten from all piles

    if max_hours < len(piles):
            return -1 # min 1h per pile and 4 piles then we need 4h and if max_hour is 3 then incorrect ask

    if max_hours == len(piles):
         return right # min 1h per pile and 4 piles then we need 4h and if max_hour is 4 then return maxPile right

    while left <= right:

        speed = (left + right) // 2

        total_hours = 0

        for pile in piles:

            hours = pile // speed
            remainder = pile % speed

            if remainder > 0:
                hours += 1

            total_hours += hours

        if total_hours <= max_hours:
            right = speed - 1    # YES → search LEFT

        else:
            left = speed + 1     # NO → search RIGHT

    return left

#Piles = [3, 6, 7, 11]
# Maximum allowed time = 8 hours

#        SEARCH FOR SPEED
#        [1 ........... 11]
#                 |
#                 v
#        Candidate speed = K
#                 |
#                 v
#        Calculate time per pile
#                 |
#        +--------+--------+
#        |        |        |
#       3/K      6/K      7/K ... 11/K
#        |        |        |
#        v        v        v
#       ceil     ceil     ceil
#        |        |        |
#        +--------+--------+
#                 |
#                 v
#         Add all required hours
#                 |
#                 v
#          total_hours <= 8?
#              /       \
#            YES        NO
#             |          |
#          Try lower   Try higher
#            speed       speed

# https://www.youtube.com/watch?v=LzZFUTWE55c
import math
def banana_eat_speed_per_hour():
    piles = [3, 6, 7, 11]
    max_hours = 8
    low = 1
    high = max(piles) # intuition max pile value, ensures all banana is eaten from all piles
    best_speed = float("inf") # max integer but start with float and division later convert this val to int or use max pile at init

    if max_hours < len(piles):
            return -1 # min 1h per pile and 4 piles then we need 4h and if max_hour is 3 then incorrect ask

    if max_hours == len(piles):
         return high # min 1h per pile and 4 piles then we need 4h and if max_hour is 4 then return maxPile right

    # pile[defined array with value]
    # speed[1 2 3 4 ... 11] .. we change speed
    while low <= high:
        speed = low + (high-low)//2 #avoid overflow

        if is_possible_to_eat_at_this_speed(piles, speed, max_hours) == True:
          best_speed = speed    #store speed
          high = speed - 1      #reduce speed by going to left side
        else:
          low = speed + 1

    return best_speed

def is_possible_to_eat_at_this_speed(piles, speed, max_hours):
     time = 0
     for pile in piles:
          time = time + math.ceil(piles/speed) # 7pile/3speed=got 2 expected 3 therefore use ciel

     return time <= max_hours


# 0875 · Koko Eating Bananas · Medium
# https://leetcode.com/problems/koko-eating-bananas/
# Pattern: binary_search
#
# piles = [3, 6, 7, 11],  h = 8  ->  Output: 4
#
# ================================================================================
# SEARCH SPACE: answer candidates 1..max(piles), NOT the piles array itself
# ================================================================================
#   k (speed):       1    2    3  | [4]   5    6    7    8    9   10   11
#   hours needed:   27   15   10  |  8    8    6    6    5    5    5    4
#   valid (<= 8h):   F    F    F  |  T    T    T    T    T    T    T    T
#                                   ^
#                             FIRST TRUE = 4  (minimum speed)
#
# ================================================================================
# BINARY SEARCH TRACE
# ================================================================================
#   Step 1: [1..11] -> mid=6  -> 6h <= 8h TRUE  -> save ans=6, search LEFT [1..5]
#   Step 2: [1..5]  -> mid=3  -> 10h > 8h FALSE -> too slow, search RIGHT [4..5]
#   Step 3: [4..5]  -> mid=4  -> 8h <= 8h TRUE  -> save ans=4, search LEFT [4..3] STOP
#
# WHY 4:
#   k=3 takes 10h -> FAIL (10 > 8)
#   k=4 takes  8h -> PASS (8 <= 8)  <- minimum valid speed
#   k=5..11 also pass but we want MINIMUM


def can_finish(piles: list[int], h: int, speed: int) -> bool:
    """BLOCK 1 (The Judge): Returns True if Koko can eat all piles in <= h hours."""
    total_hours = 0

    for pile in piles:
        # Round-up division: (pile + speed - 1) // speed
        total_hours += (pile + speed - 1) // speed

        # Optimization: stop early if we already exceeded h hours
        if total_hours > h:
            return False

    return True

### koko eating banana
#
# def min_eating_speed(piles: list[int], h: int) -> int:
#     """BLOCK 2 (The Smart Guesser): Finds the minimum valid speed using Binary Search."""
#     # Edge cases
#     if h < len(piles):
#         return -1           # Impossible: needs at least 1 hour per pile
#     if h == len(piles):
#         return max(piles)   # Must finish every pile in exactly 1 hour each
#
#     low = 1
#     high = max(piles)
#     best_speed = high
#
#     while low <= high:
#         mid = low + (high - low) // 2
#
#         if can_finish(piles, h, mid):
#             best_speed = mid   # Valid speed! Save it...
#             high = mid - 1     # ...and try to go slower (search LEFT)
#         else:
#             low = mid + 1      # Too slow! Must go faster (search RIGHT)
#
#     return best_speed
#
#
# class Solution:
#     def minEatingSpeed(self, piles: list[int], h: int) -> int:
#         return min_eating_speed(piles, h)
#
#
# test_cases = [
#     {"input": ([3, 6, 7, 11], 8), "expected": 4},
#     {"input": ([30, 11, 23, 4, 20], 5), "expected": 30},
#     {"input": ([30, 11, 23, 4, 20], 6), "expected": 23},
#     {"input": ([1, 1, 1, 1], 4), "expected": 1},
# ]
#
# if __name__ == "__main__":
#     import sys, os
#     sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
#     from patterns._runner import run_tests
#     run_tests(Solution, test_cases)



if __name__ == "__main__":
    cases = [
        (7, 4),   # versions 1-7, bad from 4
        (5, 4),   # versions 1-5, bad from 4
        (4, 4),   # exactly at the boundary
    ]
    for n, expected in cases:
        result = firstBadVersion(n)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}  firstBadVersion({n}) = {result}  expected={expected}")
