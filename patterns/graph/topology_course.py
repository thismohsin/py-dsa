# # numCourses = 4
# #
# # prerequisites = [
# #     [1, 0],
# #     [2, 0],
# #     [3, 1],
# #     [3, 2]
# # ]
# # 0A = Course A
# # 1B = Course B
# # 2C = Course C
# # 3D = Course D
# #
# # Rule: [course, prerequisite]
# #
# # [1,0] = 1B needs 0A first
# # [2,0] = 2C needs 0A first
# # [3,1] = 3D needs 1B first
# # [3,2] = 3D needs 2C first
#
# graph = [[], [], [], []]
# indegree = [0, 0, 0, 0]
#
# for course, prereq in prerequisites:
#     #[course, prereq] here prereq is first node dependent on next node course to be done now.
#     graph[prereq].append(course)
#     indegree[course] += 1 # index represent connect of course [0 1 2 3]
#
# INPUT [1,0]
#        |
#        +--> 0A ---> 1B 🔒
#        |
#        +--> graph[0].append(1) # 0->1
#        +--> indegree[1] += 1 #[0 1 0 0]
#
# INPUT [2,0]
#        |
#        +--> 0A ---> 2C 🔒
#        |
#        +--> graph[0].append(2)  # 0->1 + 0->2
#        +--> indegree[2] += 1 #[0 1 1 0]
#
# INPUT [3,1]
#        |
#        +--> 1B ---> 3D 🔒
#        |
#        +--> graph[1].append(3) # 0->1 + 0->2 + 1->3
#        +--> indegree[3] += 1 #[0 1 1 1]
#
# INPUT [3,2]
#        |
#        +--> 2C ---> 3D 🔒
#        |
#        +--> graph[2].append(3)  # 0->1 + 0->2 + 1->3 + 2->3
#        +--> indegree[3] += 1 #[0 1 1 2]
#
#       complete graph and indegree representation:
#  graph output
#  graph[0A] = [1B, 2C]
#  graph[1B] = [3D]
#  graph[2C] = [3D]
#  graph[3D] = []
#  pad lock indegree [0 1 1 2]
# see graph below

####### UNLOCKING with NEIGHBORS (BFS) #######
# ========================================================
#              LEETCODE 207 - COURSE SCHEDULE
# ========================================================
#
# 1. GRAPH (WHO UNLOCKS WHOM)
# --------------------------------------------------------
#
#  graph[0A] = [1B, 2C]
#  graph[1B] = [3D]
#  graph[2C] = [3D]
#  graph[3D] = []
#
#                   0A 🔓
#                  /     \
#                 v       v
#               1B 🔒    2C 🔒
#                  \     /
#                   v   v
#                    3D 🔒🔒
#
#
# 2. INDEGREE (NUMBER OF LOCKS)
# --------------------------------------------------------
#
#  Course:       0A    1B    2C    3D
#  Locks:         0     1     1     2
#
#  indegree =   [0,    1,    1,    2]
#
#
# 3. BFS - PUSH / POP / REDUCE
# --------------------------------------------------------
#
#  INITIAL:
#  ---------------------------------
#  PUSH 0A (because indegree = 0)
#
#  QUEUE = [0A]
#
#
#  STEP 1: POP 0A
#  ---------------------------------
#  Complete 0A ✓
#
#  Visit graph[0A] = [1B, 2C]
#
#  REDUCE 1B: 1 → 0 🔓
#  REDUCE 2C: 1 → 0 🔓  #indegree[0,    0,    0,    2]
#
#  PUSH 1B
#  PUSH 2C
#
#  QUEUE = [1B, 2C]
#
#
#  STEP 2: POP 1B
#  ---------------------------------
#  Complete 1B ✓
#
#  Visit graph[1B] = [3D]
#
#  REDUCE 3D: 2 → 1 🔒   #[0,    0,    0,    1]
#
#  Still locked. DON'T PUSH.
#
#  QUEUE = [2C]
#
#
#  STEP 3: POP 2C
#  ---------------------------------
#  Complete 2C ✓
#
#  Visit graph[2C] = [3D]
#
#  REDUCE 3D: 1 → 0 🔓   #[0,    0,    0,    0]
#
#  PUSH 3D
#
#  QUEUE = [3D]
#
#
#  STEP 4: POP 3D
#  ---------------------------------
#  Complete 3D ✓
#
#  Visit graph[3D] = []   # indgeree[0,    0,    0,    0]
#
#  No neighbors.
#
#  QUEUE = []
#
#
# 4. FINAL RESULT
# --------------------------------------------------------
#
#  Course:       0A    1B    2C    3D
#  Completed:     ✓     ✓     ✓     ✓
#
#  completed = 4
#  numCourses = 4
#
#  return completed == numCourses
#
#  return 4 == 4
#
#  OUTPUT = TRUE
# ========================================================