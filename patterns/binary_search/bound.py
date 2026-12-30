##### BOUND
# nums = [3, 4, 7, 7, 7, 9, 12, 15]
#
# Lower Bound	First >= 7	Index 2 value 7
# Lower Bound	First >= 8	Index 5 value 9
#
# Upper Bound	First > 7	Index 5 value 9
# Upper Bound	First > 8	Index 5	9

# Index:    0   1   2   3   4       5   6   7
# Ages:    [3] [4] [7] [7] [7]     [9] [12][15]
#                           ▲       ▲
#                      Last 7-yr   First person
#                      (Too young) allowed in!
#
# Sign A (upper_bound(7)): "You must be OLDER than 7 (> 7)
# The 7-year-olds (indices 2, 3, 4) are not older than 7, so they get skipped.
# Who is the very first person in line older than 7? The 9-year-old at Index 5
#
# Sign B (lower_bound(8)): "You must be 8 OR OLDER (>= 8)"
# The 7-year-olds (indices 2, 3, 4) are still too young.
# There is no 8-year-old in line
# Who is the very first person in line who is 8 or older? The exact same 9-year-old at Index 5!

######################################

#### LOWER BOUND
#         0  1  2  3  4  5  6  7
# nums = [3, 4, 7, 7, 7, 9, 12, 15]
#               |        |   |
#               7        8   12
# lower_bound of 7 is 7 idx2
# lower_bound of 8 is 9 idx5
# lower_bound of 9 is 9 idx5
# lower_bound of 15 is 15 idx7
# lower_bound of 1 is 3 idx0
# lower_bound of 20 is - idx is len(arr)

#### UPPER BOUND
#         0  1  2  3  4  5  6  7
# nums = [3, 4, 7, 7, 7, 9, 12, 15]
#         1              7       12
#                          8
# upper_bound of 7 is 9 idx5
# upper_bound of 8 is 9 idx5 #consider it as insertion index **
# upper_bound of 9 is 12 idx6
# upper_bound of 15 is - idx is len(arr) **
# upper_bound of 1 is 3 idx0
# upper_bound of 20 is - idx is len(arr)


def lower_bound(nums, target):
    left = 0
    right = len(nums) - 1
    ans = len(nums)   # default: target larger than all elements

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] < target:
            left = mid + 1 #search for answer

        # CASE 2: Middle is equal (valid candidate, search LEFT for earlier)
        elif nums[mid] == target:
            ans = mid #lower_bound of 7 is 7 idx2
            right = mid - 1 #DIFF 7 7 7 if we are at first or middle 7, keep pushing toward first 7 to find first occ

        # CASE 3: Middle is greater (valid candidate, search LEFT for smaller)
        elif nums[mid] > target:
            ans = mid   #lower_bound of 8 is 9 idx5 # next element
            right = mid - 1 #search for answer

    return ans

def upper_bound(nums, target):
    left = 0
    right = len(nums) - 1
    ans = len(nums)   # default: no element is strictly > target (e.g., target = 15 or 20)

    while left <= right:
        mid = (left + right) // 2

        # CASE 1: Middle is smaller (not > target, search RIGHT)
        if nums[mid] < target:
            left = mid + 1 #we searching answer

        # CASE 2: Middle is equal (not strictly > target, skip all duplicates to the RIGHT)
        elif nums[mid] == target:
            left = mid + 1  # 7, 7, 7 if we are at first or middle 7, keep pushing toward last 7

        # CASE 3: Middle is greater (valid candidate! save ans and search LEFT for earlier > target)
        elif nums[mid] > target:
            ans = mid        #upper_bound of 7 is 9 idx5 (and upper_bound of 8 is 9 idx5) store and keep looking for first answer > target
            right = mid - 1  #we searching answer

    return ans


if __name__ == "__main__":
    nums = [3, 4, 7, 7, 7, 9, 12, 15]
    print(f"nums = {nums}")

    lb_cases = [
        (7,  2, "first >= 7 is 7 at idx 2"),
        (8,  5, "first >= 8 is 9 at idx 5"),
        (9,  5, "first >= 9 is 9 at idx 5"),
        (15, 7, "first >= 15 is 15 at idx 7"),
        (1,  0, "first >= 1 is 3 at idx 0"),
        (20, 8, "no element >= 20 -> len(arr)"),
    ]
    print("\n--- lower_bound ---")
    for target, expected, note in lb_cases:
        result = lower_bound(nums, target)
        status = "PASS" if result == expected else "FAIL"
        print(f"  {status}  lower_bound({target}) = {result}  expected={expected}  # {note}")

    ub_cases = [
        (7,  5, "first > 7 is 9 at idx 5"),
        (8,  5, "first > 8 is 9 at idx 5"),
        (9,  6, "first > 9 is 12 at idx 6"),
        (15, 8, "no element > 15 -> len(arr)"),
        (1,  0, "first > 1 is 3 at idx 0"),
        (20, 8, "no element > 20 -> len(arr)"),
    ]
    print("\n--- upper_bound ---")
    for target, expected, note in ub_cases:
        result = upper_bound(nums, target)
        status = "PASS" if result == expected else "FAIL"
        print(f"  {status}  upper_bound({target}) = {result}  expected={expected}  # {note}")