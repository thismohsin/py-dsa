def find_min_and_max_in_rotating_array(nums: list[int]) -> tuple[int, int]:
    if not nums:
        raise ValueError("Array cannot be empty")

    left = 0
    right = len(nums) - 1

    # Case 1: Array is NOT rotated (or has only 1 element)
    # Example: [1, 2, 3, 4, 5] -> first is min, last is max
    if nums[left] <= nums[right]:
        return nums[left], nums[right]

    # Case 2: Array IS rotated -> binary search for the single drop point
    while left <= right:
        mid = left + (right - left) // 2

        # Condition A: Drop is right AFTER mid (e.g., [..., 7, 0, ...])
        # Both halves around the drop are sorted -> mid is max, mid + 1 is min
        if mid < right and nums[mid] > nums[mid + 1]:
            min_val = nums[mid + 1]
            max_val = nums[mid]
            return min_val, max_val

        # Condition B: Drop is right BEFORE mid (e.g., [..., 7, 0, ...])
        # Both halves around the drop are sorted -> mid - 1 is max, mid is min
        if mid > left and nums[mid - 1] > nums[mid]:
            min_val = nums[mid]
            max_val = nums[mid - 1]
            return min_val, max_val

        # Condition C: Left half [left ... mid] is cleanly sorted
        # Since there is no drop on the left, the drop MUST be on the right
        if nums[left] <= nums[mid]:
            left = mid + 1

        # Condition D: Right half [mid ... right] is cleanly sorted
        # Since there is no drop on the right, the drop MUST be on the left
        else:
            right = mid - 1

    # Fallback (unreachable for valid rotated arrays with unique elements)
    return nums[0], nums[-1]


# --- Quick Verification ---
if __name__ == "__main__":
    print(find_min_and_max_in_rotating_array([4, 5, 6, 7, 0, 1, 2]))  # Output: (0, 7)
    print(find_min_and_max_in_rotating_array([7, 0, 1, 2, 4, 5, 6]))  # Output: (0, 7)
    print(find_min_and_max_in_rotating_array([2, 3, 4, 5, 1]))        # Output: (1, 5)
    print(find_min_and_max_in_rotating_array([1, 2, 3, 4, 5]))        # Output: (1, 5)
    print(find_min_and_max_in_rotating_array([42]))                   # Output: (42, 42)
