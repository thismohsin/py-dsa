# ### NGE # look right  value ---
# arr = [4, 5, 2, 10] => [5 10 10 -1]
# for greater pop smaller

# Step        | Pop smaller | Fill res[i]   | Push | Stack (bottom->top) | Result
# ------------+-------------+---------------+------+---------------------+---------------
# i=3 (val 10)| none        | res[3] = -1   | 10   | [10]                | [ _,  _,  _, -1]
# i=2 (val 2) | none        | res[2] = 10   | 2    | [10, 2]             | [ _,  _, 10, -1]
# i=1 (val 5) | pop 2       | res[1] = 10   | 5    | [10, 5]             | [ _, 10, 10, -1]
# i=0 (val 4) | none        | res[0] = 5    | 4    | [10, 5, 4]          | [ 5, 10, 10, -1]


# ### PGE #look left value
# arr = [4, 5, 2, 10] => [-1 -1 5 -1]
# for greater pop smaller
# Step        | Pop smaller | Fill res[i]   | Push | Stack (bottom->top) | Result
# ------------+-------------+---------------+------+---------------------+---------------
# i=0 (val 4) | none        | res[0] = -1   | 4    | [4]                 | [-1,  _,  _,  _]
# i=1 (val 5) | pop 4       | res[1] = -1   | 5    | [5]                 | [-1, -1,  _,  _]
# i=2 (val 2) | none        | res[2] = 5    | 2    | [5, 2]              | [-1, -1,  5,  _]
# i=3 (val 10)| pop 2, 5    | res[3] = -1   | 10   | [10]                | [-1, -1,  5, -1]


# --------

# ### NSE #look left value
# arr = [4, 5, 2, 10] => [2 2 -1 -1]
# for greater pop bigger
# Step        | Pop bigger  | Fill res[i]   | Push | Stack (bottom->top) | Result
# ------------+-------------+---------------+------+---------------------+---------------
# i=3 (val 10)| none        | res[3] = -1   | 10   | [10]                | [ _,  _,  _, -1]
# i=2 (val 2) | pop 10      | res[2] = -1   | 2    | [2]                 | [ _,  _, -1, -1]
# i=1 (val 5) | none        | res[1] = 2    | 5    | [2, 5]              | [ _,  2, -1, -1]
# i=0 (val 4) | pop 5       | res[0] = 2    | 4    | [2, 4]              | [ 2,  2, -1, -1]


# ### PSE #look right value
# arr = [4, 5, 2, 10] => [-1 4 -1 -2]
# for greater pop bigger
# Step        | Pop bigger  | Fill res[i]   | Push | Stack (bottom->top) | Result
# ------------+-------------+---------------+------+---------------------+---------------
# i=0 (val 4) | none        | res[0] = -1   | 4    | [4]                 | [-1,  _,  _,  _]
# i=1 (val 5) | none        | res[1] = 4    | 5    | [4, 5]              | [-1,  4,  _,  _]
# i=2 (val 2) | pop 5, 4    | res[2] = -1   | 2    | [2]                 | [-1,  4, -1,  _]
# i=3 (val 10)| none        | res[3] = 2    | 10   | [2, 10]             | [-1,  4, -1,  2]


####

# ------------|
# NGE and PGE |> pop smaller
# NSE and PSE |> pop greater
# ------------|
#RL^(nxt)- LR^(prev)


# pop smaller
#  while len(stack) > 0:
#             peek_element = stack[-1]
#             # CHANGE 2: Pop SMALLER or equal (<=)
#             if peek_element <= curr_element:
#                 stack.pop()
#             else:
#                 break

# pop greater
#  while len(stack) > 0:
#             peek_element = stack[-1]
#             # CHANGE 2: Pop Greater or equal (<=)
#             if peek_element >= curr_element:
#                 stack.pop()
#             else:
#                 break


def nextGreater(self, arr):
    n = len(arr)
    result = [-1] * n
    stack = []

    # CHANGE 1: RIGHT to LEFT
    for i in range(n - 1, -1, -1):
        curr_element = arr[i]

        # REMOVE
        while len(stack) > 0:
            peek_element = stack[-1]
            # CHANGE 2: Pop SMALLER or equal (<=)
            if peek_element <= curr_element:
                stack.pop()
            else:
                break

        # ANSWER (Always same)
        if len(stack) > 0:
            result[i] = stack[-1]

        # PUSH (Always same)
        stack.append(curr_element)

    return result



