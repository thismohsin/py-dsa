# nums = [3, 4, 7, 7, 7, 9, 12, 15]
#               |
def first_occurrence(nums, target):
    left = 0
    right = len(nums) - 1
    ans = -1                # Default: return -1 if target does not exist

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] < target:
            left = mid + 1

        # CASE 2: Found target! Save ans and keep pushing LEFT for first occurrence
        elif nums[mid] == target:
            ans = mid
            right = mid - 1 #DIFF 7 7 7 if we are at first or middle 7, keep pushing toward first 7 to find first occurrence

        # CASE 3: Too big, do NOT save ans (we only want exact matches)
        elif nums[mid] > target:
            #NO LONGER NEEDED NEXT ELEMENT ans = mid   lower_bound of 8 is 9 idx5 # next element
            right = mid - 1

    return ans

# nums = [3, 4, 7, 7, 7, 9, 12, 15]
#                     |
def last_occurrence(nums, target):
    left = 0
    right = len(nums) - 1
    ans = -1                # Default: return -1 if target does not exist

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] < target:
            left = mid + 1

        # CASE 2: Found target! Save ans and keep pushing RIGHT for last occurrence
        elif nums[mid] == target:
            ans = mid
            left = mid + 1  # 7, 7, 7 if we are at first or middle 7, keep pushing toward last 7

        elif nums[mid] > target:
            right = mid - 1

    return ans


if __name__ == "__main__":
    nums = [3, 4, 7, 7, 7, 9, 12, 15]
    print(f"nums = {nums}")

    fo_cases = [
        (7,  2,  "first 7 at idx 2"),
        (9,  5,  "first 9 at idx 5"),
        (1,  -1, "1 not in array"),
        (15, 7,  "first 15 at idx 7"),
        (20, -1, "20 not in array"),
    ]
    print("\n--- first_occurrence ---")
    for target, expected, note in fo_cases:
        result = first_occurrence(nums, target)
        status = "PASS" if result == expected else "FAIL"
        print(f"  {status}  first_occurrence({target}) = {result}  expected={expected}  # {note}")

    lo_cases = [
        (7,  4,  "last 7 at idx 4"),
        (9,  5,  "last 9 at idx 5"),
        (1,  -1, "1 not in array"),
        (15, 7,  "last 15 at idx 7"),
        (20, -1, "20 not in array"),
    ]
    print("\n--- last_occurrence ---")
    for target, expected, note in lo_cases:
        result = last_occurrence(nums, target)
        status = "PASS" if result == expected else "FAIL"
        print(f"  {status}  last_occurrence({target}) = {result}  expected={expected}  # {note}")
