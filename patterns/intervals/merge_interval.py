# Summary Ranges + Merge Intervals
# Pattern: intervals
#
# ================================================================================
# SUMMARY RANGES
# nums = [0, 1, 2, 4, 5, 7]  ->  ["0->2", "4->5", "7"]
#
# Walk the array; when nums[i] != nums[i-1] + 1 (gap) OR we hit the end,
# close the current range [start .. nums[i-1]] and open a new one.
# ================================================================================


def summaryRanges(nums: list[int]) -> list[str]:
    if not nums:
        return []

    res = []
    start = nums[0]

    for i in range(1, len(nums) + 1):
        # Close range if we hit the end OR find a gap
        if i == len(nums) or nums[i] != nums[i - 1] + 1:
            end = nums[i - 1]
            res.append(f"{start}->{end}" if start != end else f"{start}")

            # Start a new range if there are elements left
            if i < len(nums):
                start = nums[i]

    return res


# ================================================================================
# MERGE INTERVALS
# [[1,3], [8,10], [2,6]]
# sort   -> [[1,3], [2,6], [8,10]]
# merge  -> [[1,6], [8,10]]
#
# Overlap condition: curr_start <= prev_end
#   prev=[1,3] curr=[2,6]  ->  3>=2  overlap  -> merged end = max(3,6) = 6
#   prev=[1,6] curr=[8,10] ->  6<8   no overlap -> append [8,10]
# ================================================================================


def merge(intervals: list[list[int]]) -> list[list[int]]:
    intervals.sort(key=lambda x: x[0])  # 1. Sort by start time
    merged = [intervals[0]]

    for curr_start, curr_end in intervals[1:]:
        prev_end = merged[-1][1]

        if curr_start <= prev_end:                    # 2. Overlap condition
            # prev[1,3] curr[2,6] => 3>=2 -> merge(1,6) = max of both ends
            merged[-1][1] = max(prev_end, curr_end)
        else:                                         # 3. No overlap -> add new
            merged.append([curr_start, curr_end])

    return merged




if __name__ == "__main__":
    print("--- summaryRanges ---")
    sr_cases = [
        ([0, 1, 2, 4, 5, 7],    ["0->2", "4->5", "7"]),
        ([0, 2, 3, 4, 6, 8, 9], ["0", "2->4", "6", "8->9"]),
        ([],                     []),
        ([1],                    ["1"]),
    ]
    for nums, expected in sr_cases:
        result = summaryRanges(nums)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}  summaryRanges({nums}) = {result}  expected={expected}")

    print("\n--- merge intervals ---")
    merge_cases = [
        ([[1, 3], [8, 10], [2, 6]],          [[1, 6], [8, 10]]),
        ([[1, 4], [4, 5]],                   [[1, 5]]),
        ([[1, 4], [2, 3]],                   [[1, 4]]),
        ([[1, 2], [3, 10], [4, 8], [6, 11]], [[1, 2], [3, 11]]),
        ([[1, 1]],                           [[1, 1]]),
    ]
    for intervals, expected in merge_cases:
        result = merge([iv[:] for iv in intervals])  # copy to avoid sort mutation
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}  merge({intervals}) = {result}  expected={expected}")
