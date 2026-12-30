# general
# nums = [1, 2, 3, 4, 5]

# i => prefix[i] = prefix[i - 1] * nums[i]
# prefix output is [1, 2, 6, 24, 120]
# suffix output is [120, 120, 60, 20, 5]
#  2 3 4
#  2 6 24
# i-1 => prefix[i] = prefix[i - 1] * nums[i-1]
# prefix output is [1, 1, 2, 6, 24]
# suffix output is [120, 60, 20, 5, 1]
# 2 3 4
# 1 2 6




# def prefix_product():
#     nums = [1, 2, 3, 4, 5]
#     n = len(nums)
#     prefix = [1] * n
#     prefix[0] = nums[0]
#
#     # Carry the past forward
#     for i in range(1, n):
#         prefix[i] = prefix[i - 1] * nums[i]
#
#     print("Prefix:", prefix) # [1, 2, 6, 24, 120]
#
# def suffix_product():
#     nums = [1, 2, 3, 4, 5]
#     n = len(nums)
#     suf = [1] * n
#     suf[n - 1] = nums[n - 1]
#
#     # Carry the future backward (fixed syntax here)
#     for i in range(n - 2, -1, -1):
#         suf[i] = suf[i + 1] * nums[i]
#
#     print("Suffix:", suf)    # [120, 120, 60, 20, 5]
#
# prefix_product()
# suffix_product()


def product_except_self(nums):
    n = len(nums)
    prefix = [1] * n
    suf = [1] * n

    # 1. Build prefix (already leaves index 0 as 1)
    for i in range(1, n):
        prefix[i] = prefix[i - 1] * nums[i - 1]

    # 2. Build suffix (already leaves last index as 1)
    for i in range(n - 2, -1, -1):
        suf[i] = suf[i + 1] * nums[i + 1]

    # 3. Combine directly—no if/else guards!
    res = [1] * n
    for i in range(n):
        res[i] = prefix[i] * suf[i]

    return res

print(product_except_self([1, 2, 3, 4, 5]))
# Output: [120, 60, 40, 30, 24]




# # Index:            0   1   2    3     4
# # nums:             1   2   3    4     5
# # prefix_product:   1   2   6   24   120
#
# # nums =   [1, 2, 3, 4, 5]
# # output = [1, 2, 6, 24, 120]
# def prefix_product():
#     nums = [1, 2, 3, 4, 5]
#     prefix = [1] * len(nums)#len=5 last idx is 4  # why 1 default - because product
#     prefix[0] = nums[0]
#     for i in range(1, len(nums)):
#         prefix[i] = prefix[i - 1] * nums[i] ## carry the past forward
#
#     print(prefix)
#
# def suffix_product():
#     nums = [1, 2, 3, 4, 5]
#     n = len(nums)
#     suf = [1] * n
#     suf[n-1] = nums[n-1]
#     for i in range(n-2, -1, -1):
#         suf[i] = suf[i+1] * nums[i]      # carry the future backward
#
#
#
# # prefix = "what I've seen BEHIND me"
# # suffix = "what I'll see AHEAD of me"
#
# # Same idea, opposite direction.
#
# # For index i, excluding itself:
# #    left  part  = pre[i-1]
# #    right part  = suf[i+1]
# #    (so they meet around i → next topic D3)
#
# #         [ pre[i-1] ] ( i ) [ suf[i+1] ]
#         # ◄───────────  ▲  ───────────►
#
#
# # nums = [1, 2, 3, 4]
# # o/p = [24, 12, 8, 6]
#
#
# # nums = [1, 2, 3, 4]
# # --- FIRST PASS
# # get product of prev position only excluding self
# # Index:       0    1    2    3
# # Nums:        1    2    3    4  .+-- left side [1,2,3,4], product ignored
# #              |    |    |    +-- Left side = [1,2,3], product = 6
# #              |    |    +-- Left side = [1,2], product = 2
# #              |    |
# #              |    +-- Left side = [1], product = 1
# #              |
# #              +------- Left side = [],  product = 1
#
# # -- SECOND PASS
# # nums   = [1, 2, 3, 4]
# # first pass : = [1, 1, 2, 6]
# # reverse pass = [24, 12, 4, 1]
# # result = [24, 12, 8, 6]
#
# # nums  = [ 1 ][ 2 ][ 3 ][ 4 ]
# # idx       0    1    2    3
#
# # 3 separate passes, 3 separate arrays (clear, not space-optimal)
#
#
# # ────────── PASS 1: LEFT (→) ──────────
# # left[i] = product of everything BEFORE i
#
# # left[0] = 1                        # nothing on the left
# # left[1] = left[0] * nums[0] = 1
# # left[2] = left[1] * nums[1] = 2
# # left[3] = left[2] * nums[2] = 6
#
# # left  = [ 1 ][ 1 ][ 2 ][ 6 ]
#
#
# # ────────── PASS 2: RIGHT (←) ──────────
# # right[i] = product of everything AFTER i
#
# # right[3] = 1                       # nothing on the right
# # right[2] = right[3] * nums[3] = 4
# # right[1] = right[2] * nums[2] = 12
# # right[0] = right[1] * nums[1] = 24
#
# # right = [ 24 ][ 12 ][ 4 ][ 1 ]
#
#
# # ────────── PASS 3: MULTIPLY ──────────
# # out[i] = left[i] * right[i]
#
# # left   =  1    1    2    6
# # right  =  24   12   4    1
# #           ×    ×    ×    ×
# # out    = [ 24 ][ 12 ][ 8 ][ 6 ]
#
# def product_without_self():
#     nums  = [ 1, 2, 3, 4 ]
#     n = len(nums)
#     left  = [1] * n
#     right = [1] * n
#     out   = [1] * n
#
#     # PASS 1: left  →
#     for i in range(1, n):
#         left[i] = left[i-1] * nums[i-1]      # product before i
#
#     # PASS 2: right ←
#     # nums  = [1, 2, 3, 4]
#     # right = [1, 1, 1, 1]
#     # i=2 : right[2] = right[3] * nums[3] = 1 * 4 = 4
#     # right = [1, 1, 4, 1]
#     # i=1 : right[1] = right[2] * nums[2] = 4 * 3 = 12
#     # right = [1, 12, 4, 1]
#     # i=0 : right[0] = right[1] * nums[1] = 12 * 2 = 24
#     # right = [24, 12, 4, 1]
#
#     for i in range(n-2, -1, -1): #n-1 is where we start in general AND go uptill 0 AND -1 backward
#         right[i] = right[i+1] * nums[i+1]    # product after i
#
#     # PASS 3: combine
#     for i in range(n):
#         out[i] = left[i] * right[i]
#
