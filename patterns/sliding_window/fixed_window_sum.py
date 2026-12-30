# sliding_window · Fixed Window Sum · Fundamental
# Pattern: sliding_window
#
# Instead of re-summing each window from scratch (O(k) each),
# slide the sum: add the new right element, drop the old left element.
#
# nums = [2, 1, 5, 1, 3, 2],  k = 3
# [2, 1, 5]  -> 8
# [1, 5, 1]  -> 7
# [5, 1, 3]  -> 9
# [1, 3, 2]  -> 6
#
# RUNNING SUM TRICK:
#   Init:  window_sum = sum(nums[:k])  (first window)
#   Slide: window_sum += nums[right]   (add new element)
#          window_sum -= nums[left]    (drop old element)


def running_window_sum(nums, k):

    window_sum = sum(nums[:k])

    left = 0
    right = k - 1

    print(window_sum)

    while right < len(nums) - 1:

        # Expand window
        right += 1
        window_sum += nums[right]

        # Shrink window
        if right - left + 1 > k:
            window_sum -= nums[left]
            left += 1

        # Process valid window
        if right - left + 1 == k:
            print(window_sum)


def max_window_sum(nums, k):
    window_sum = sum(nums[:k])  # k=3 then idx[0,1,2]
    max_sum = window_sum

    left = 0          # slow ptr
    right = k - 1     # k=3 then [(k-1) 2, 3 4 5 6 n-1]

    while right < len(nums) - 1:  # fast ptr

        # Expand window
        right += 1
        window_sum += nums[right]

        # Shrink if window size exceeds k
        if right - left + 1 > k:
            window_sum -= nums[left]
            left += 1

        # Update maximum
        if right - left + 1 == k:
            max_sum = max(max_sum, window_sum)

    return max_sum


def min_sum_subarray(nums, k):
    window_sum = sum(nums[:k])
    min_sum = window_sum

    left = 0
    right = k - 1

    while right < len(nums) - 1:

        # Expand window
        right += 1
        window_sum += nums[right]

        # Shrink window
        if right - left + 1 > k:
            window_sum -= nums[left]
            left += 1

        # Update minimum
        if right - left + 1 == k:
            min_sum = min(min_sum, window_sum)

    return min_sum


# fixed window + avg (sum / k)
# nums = [2, 1, 5, 1, 3, 2],  k = 3
# -> [2.666..., 2.333..., 3.0, 2.0]
def average_subarray(nums, k):

    window_sum = sum(nums[:k])

    left = 0
    right = k - 1

    averages = []

    # Process initial window
    averages.append(window_sum / k)

    while right < len(nums) - 1:

        # Expand window
        right += 1
        window_sum += nums[right]

        # Shrink window
        if right - left + 1 > k:
            window_sum -= nums[left]
            left += 1

        # Calculate average
        if right - left + 1 == k:
            averages.append(window_sum / k)

    return averages


if __name__ == "__main__":
    nums = [2, 1, 5, 1, 3, 2]
    k = 3
    print(f"nums={nums}, k={k}")
    print("--- window sums ---")
    running_window_sum(nums, k)
    print(f"--- max sum: {max_window_sum(nums, k)} ---")     # Expected: 9
    print(f"--- min sum: {min_sum_subarray(nums, k)} ---")   # Expected: 6
    print(f"--- averages: {average_subarray(nums, k)} ---")  # Expected: [2.666..., 2.333..., 3.0, 2.0]
