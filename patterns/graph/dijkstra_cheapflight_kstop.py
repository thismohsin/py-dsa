from collections import deque

# ***************************
# ================================================================================
#   HOW ALL 4 PIECES FIT TOGETHER (ONE UNIFIED MACHINE)
# ================================================================================
#
#   1. DEPTH & STOPS (The Conveyor Belt)
#      • `while` = Steps forward 1 flight leg at a time (0 legs -> 1 leg -> ... -> k+1 legs).
#      • `for _ in range(len(queue)):` = Clears EVERY city standing at the current leg
#        before the clock ticks `stops += 1`.
#
#        Leg 0 (stops=0):  [ src ]
#                             │
#        Leg 1 (stops=1):  [ all cities 1 flight away ]
#                             │
#        Leg 2 (stops=2):  [ all cities 2 flights away ]  --> STOP if k = 1!
#
#   2. DESTINATION PATH (The Scoreboard `min_cost`)
#      • We do NOT stop when we first touch `dst` (because a 2-flight path might be
#        cheaper than a 1-flight path!).
#      • Instead, `min_cost` acts like a live leaderboard:
#          - Starts at `[0, inf, inf, inf]`
#          - Every time ANY legal wave reaches `dst` cheaper, `min_cost[dst]` updates.
#          - At the very end: if `min_cost[dst]` is still `inf` -> never reached (-1).
#
#   3. WHY NO VALID PATH IS EVER MISSED (The Dominance Rule)
#      Suppose two routes land at the SAME city `X` on the SAME leg:
#
#        Route 1:  src ──────> (City X)   Cost: $10   [KEPT in queue]
#        Route 2:  src ──────> (City X)   Cost: $50   [DROPPED: $50 > $10]
#
#      Why dropping Route 2 NEVER misses a winning path:
#        • Both are at the exact same City X.
#        • Both have the exact same remaining stops left.
#        • Route 1 is strictly cheaper, so any future path built from Route 1
#          will ALWAYS beat the exact same future path built from Route 2.
# ================================================================================
# Input:
#   n = 4, src = 0, dst = 3, k = 1  (Max 1 stop = 2 flight legs max)
#   flights = [[0, 1, $5], [0, 2, $50], [1, 2, $5], [2, 3, $20]]
#
# Output:
#   70  (Route: 0 -> 2 -> 3)
#
#           $5                $5                $20
#    (0) --------> (1) --------> (2) --------> (3)
#     |                           ^
#     └────────── $50 ────────────┘
#
#    Adjacency List (`graph`):
#      graph[0] -> [(1, $5), (2, $50)]
#      graph[1] -> [(2, $5)]
#      graph[2] -> [(3, $20)]
#      graph[3] -> []
#
# ================================================================================
#   2. PATH EXPLORATION TREE (How the Code Walks the Map Above)
# ================================================================================
#
#   START (0 legs flown, stops = 0):
#                          (0)  [cost: $0, path: 0]
#                         /   \
#                ($5)    /     \    ($50)
#                       v       v
#   ------------------------------------------------------------------------------
#   LEG 1 COMPLETE (1 flight taken = 0 stops, stops becomes 1 <= k=1):
#                (1)                 (2)
#        [cost: $5, path: 0->1]   [cost: $50, path: 0->2]
#
#                 |                   |
#           ($5)  |                   |  ($20)
#                 v                   v
#   ------------------------------------------------------------------------------
#   LEG 2 COMPLETE (2 flights taken = 1 stop, stops becomes 2 > k=1 -> STOP!):
#                (2)                 (3)  <-- REACHED DST=3!
#       [cost: $10, path: 0->1->2]  [cost: $70, path: 0->2->3]  <-- VALID WINNER!
#                 |
#          ($20)  X  <-- CUT OFF! (Needs Leg 3 = 2 stops, which breaks k=1)
#                 v
#                (3)
#      [cost: $30, path: 0->1->2->3] <-- NEVER EXPLORED!
#
#
# ================================================================================
#   3. SUMMARY OF ALL POSSIBLE ROUTES TO CITY (3)
# ================================================================================
#   Route A:  0 -> 2 -> 3       |  2 flights (1 stop  <= k=1)  |  Cost: $70  [SELECTED]
#   Route B:  0 -> 1 -> 2 -> 3  |  3 flights (2 stops >  k=1)  |  Cost: $30  [BLOCKED]
#
#   Final Answer: 70
#
#
# BFS :****
# • Outer box (while) = Moves vertically down to the next floor (stops = 0 → stops = 1 → stops = 2 STOP).
# • Inner box (for) = Sweeps horizontally across all nodes currently sitting on that single floor.
#   range(len(queue)) takes a fixed snapshot of the number before the for loop starts.
#
#
#    START (Before `while` loop starts):
#       queue = [ (city=0, cost=$0) ]
#       stops = 0
#
#     ╔══════════════════════════════════════════════════════════════════════════╗
#     ║  WHILE TURN 1:  `while queue and stops <= 1:`  (stops is 0 -> TRUE!)     ║
#     ║                                                                          ║
#     ║    ┌──────────────────────────────────────────────────────────────────┐  ║
#     ║    │  FOR LOOP (`for _ in range(1):` -> runs 1 time for the 1 node)   │  ║
#     ║    │                                                                  │  ║
#     ║    │                    (0)  [cost: $0, path: 0]   <-- POPPED         │  ║
#     ║    │                   /   \                                          │  ║
#     ║    │          ($5)    /     \    ($50)                                │  ║
#     ║    │                 v       v                                        │  ║
#     ║    │      (1) [cost: $5]   (2) [cost: $50]         <-- PUSHED         │  ║
#     ║    └──────────────────────────────────────────────────────────────────┘  ║
#     ║                                                                          ║
#     ║    After FOR finishes:  `stops += 1`  -->  stops becomes 1               ║
#     ╚══════════════════════════════════════════════════════════════════════════╝
#                                        │
#                                        ▼
#     ╔══════════════════════════════════════════════════════════════════════════╗
#     ║  WHILE TURN 2:  `while queue and stops <= 1:`  (stops is 1 -> TRUE!)     ║
#     ║                                                                          ║
#     ║    ┌──────────────────────────────────────────────────────────────────┐  ║
#     ║    │  FOR LOOP (`for _ in range(2):` -> runs 2 times for 2 nodes)     │  ║
#     ║    │                                                                  │  ║
#     ║    │      Iteration 1: POP (1) [$5]      Iteration 2: POP (2) [$50]   │  ║
#     ║    │                    |                              |              │  ║
#     ║    │              ($5)  |                              |  ($20)       │  ║
#     ║    │                    v                              v              │  ║
#     ║    │      PUSH (2) [cost: $10]           PUSH (3) [cost: $70]         │  ║
#     ║    └──────────────────────────────────────────────────────────────────┘  ║
#     ║                                                                          ║
#     ║    After FOR finishes:  `stops += 1`  -->  stops becomes 2               ║
#     ╚══════════════════════════════════════════════════════════════════════════╝
#                                        │
#                                        ▼
#     ╔══════════════════════════════════════════════════════════════════════════╗
#     ║  WHILE TURN 3:  `while queue and stops <= 1:`  (stops is 2 -> FALSE!)    ║
#     ║                                                                          ║
#     ║    >>> `while` STOPS IMMEDIATELY! The `for` loop NEVER runs for Turn 3!  ║
#     ║    >>> So `(2) [$10]` in queue never gets popped to reach `(3) [$30]`.   ║
#     ╚══════════════════════════════════════════════════════════════════════════╝
#
#     Return `min_cost[3]` = 70!

# ==============================================================================
#  EXACT EXECUTION TRACE WITH `WHILE`, `FOR`, AND `STOP` TRIGGERS (k = 2)
# ==============================================================================
# Visual Map:
#                $10               $10               $10
#        (0) ----------> (1) ------------> (2) ------------> (3)
#        | \              ^                 ^
#    $1  |  \             | $1              |
#        v   \            |                 |
#       (4) --+-----------┘                 |
#             └───────────── $50 ───────────┘
#
# Adjacency Graph:
#   graph[0] -> [(1, $10), (2, $50), (4, $1)]
#   graph[1] -> [(2, $10)]
#   graph[2] -> [(3, $10)]
#   graph[3] -> []
#   graph[4] -> [(1, $1)]
#
# ------------------------------------------------------------------------------
# INITIALIZE (Before loops start)
# ------------------------------------------------------------------------------
#   queue    = [ (city=0, cost=$0, path=[0]) ]
#   min_cost = [ $0, inf, inf, inf, inf ]
#   stops    = 0
#
# ╔════════════════════════════════════════════════════════════════════════════╗
# ║ WHILE CHECK #1: `while queue and stops <= 2:`  (queue has 1 item, 0 <= 2)  ║
# ║                 --> TRUE! Enter Wave 1                                     ║
# ╚════════════════════════════════════════════════════════════════════════════╝
#   >> FOR LOOP SNAPSHOT: `len(queue)` is 1 -> `for _ in range(1):` (runs 1 time)
#
#      [for iter 1/1] POP (city=0, cost=$0, path=[0]):
#        • 0 -> 1 ($10): $10 < inf -> min_cost[1] = $10, PUSH (city=1, cost=$10, path=[0, 1])
#        • 0 -> 2 ($50): $50 < inf -> min_cost[2] = $50, PUSH (city=2, cost=$50, path=[0, 2])
#        • 0 -> 4 ($1):  $1  < inf -> min_cost[4] = $1,  PUSH (city=4, cost=$1,  path=[0, 4])
#
#   >> FOR LOOP ENDS (1 iteration done; 3 new items wait in queue for next wave)
#   >> `stops += 1` TRIGGERS --> `stops` becomes 1
#
#   State at end of Wave 1:
#     queue    = [ (1, $10, [0, 1]), (2, $50, [0, 2]), (4, $1, [0, 4]) ]
#     min_cost = [ $0, $10, $50, inf, $1 ]
#
# ╔════════════════════════════════════════════════════════════════════════════╗
# ║ WHILE CHECK #2: `while queue and stops <= 2:`  (queue has 3 items, 1 <= 2) ║
# ║                 --> TRUE! Enter Wave 2                                     ║
# ╚════════════════════════════════════════════════════════════════════════════╝
#   >> FOR LOOP SNAPSHOT: `len(queue)` is 3 -> `for _ in range(3):` (runs 3 times)
#
#      [for iter 1/3] POP (city=1, cost=$10, path=[0, 1]):
#        • 1 -> 2 ($10): $20 < $50 -> min_cost[2] = $20, PUSH (city=2, cost=$20, path=[0, 1, 2])
#
#      [for iter 2/3] POP (city=2, cost=$50, path=[0, 2]):
#        • 2 -> 3 ($10): $60 < inf -> min_cost[3] = $60, PUSH (city=3, cost=$60, path=[0, 2, 3])
#                                     [best_path saved =]
#
#      [for iter 3/3] POP (city=4, cost=$1, path=[0, 4]):
#        • 4 -> 1 ($1):  $2 < $10  -> min_cost[1] = $2,  PUSH (city=1, cost=$2, path=[0, 4, 1])
#
#   >> FOR LOOP ENDS (all 3 items from Wave 1 popped; 3 new items wait for Wave 3)
#   >> `stops += 1` TRIGGERS --> `stops` becomes 2
#
#   State at end of Wave 2:
#     queue    = [ (2, $20, [0, 1, 2]), (3, $60, [0, 2, 3]), (1, $2, [0, 4, 1]) ]
#     min_cost = [ $0, $2, $20, $60, $1 ]
#
# ╔════════════════════════════════════════════════════════════════════════════╗
# ║ WHILE CHECK #3: `while queue and stops <= 2:`  (queue has 3 items, 2 <= 2) ║
# ║                 --> TRUE! Enter Wave 3 (FINAL ALLOWED WAVE FOR k = 2)      ║
# ╚════════════════════════════════════════════════════════════════════════════╝
#   >> FOR LOOP SNAPSHOT: `len(queue)` is 3 -> `for _ in range(3):` (runs 3 times)
#
#      [for iter 1/3] POP (city=2, cost=$20, path=[0, 1, 2]):
#        • 2 -> 3 ($10): $30 < $60 -> min_cost[3] = $30, PUSH (city=3, cost=$30, path=[0, 1, 2, 3])
#                                     [best_path updated =]
#
#      [for iter 2/3] POP (city=3, cost=$60, path=[0, 2, 3]):
#        • graph[3] is [] (no outgoing flights)
#
#      [for iter 3/3] POP (city=1, cost=$2, path=[0, 4, 1]):
#        • 1 -> 2 ($10): $12 < $20 -> min_cost[2] = $12, PUSH (city=2, cost=$12, path=[0, 4, 1, 2])
#
#   >> FOR LOOP ENDS (all 3 items from Wave 2 popped)
#   >> `stops += 1` TRIGGERS --> `stops` becomes 3
#
#   State at end of Wave 3:
#     queue    = [ (3, $30, [0, 1, 2, 3]), (2, $12, [0, 4, 1, 2]) ]
#     min_cost = [ $0, $2, $12, $30, $1 ]
#
# ╔════════════════════════════════════════════════════════════════════════════╗
# ║ WHILE CHECK #4: `while queue and stops <= 2:`  (stops is 3 -> 3 <= 2 FALSE)║
# ║                 --> STOP CONDITION TRIGGERED! EXIT `while` IMMEDIATELY!    ║
# ╚════════════════════════════════════════════════════════════════════════════╝
#   • Notice `(city=2, cost=$12, path=[0, 4, 1, 2])` is still sitting in `queue`,
#     but because `while` exited, it NEVER gets popped to take a 4th flight to 3!
#
# FINAL RETURN:
#   min_cost[3] = $30, best_path = [0, 1, 2, 3]
# ==============================================================================

# ***************************







#  ** WE DOING BFS and MIN_COST TRACKING (Dijkstra) AT THE SAME TIME **

# ================================================================================
#   WHY WAVE-BFS COVERS ALL VALID COMBINATIONS UP TO K STOPS
# ================================================================================
#
# 1. HOW COMBINATIONS BUILD WAVE BY WAVE (1 Wave = 1 Direct Flight):
#
#    Wave 0 (Start):        [ src ]
#                              │
#                              ├── (+1 flight) ──> ALL 1-flight paths (0 stops)
#                              │
#    Wave 1 (0 stops):      [ City A, City B ]
#                              │
#                              ├── (+1 flight) ──> ALL 2-flight paths (1 stop)
#                              │
#    Wave 2 (1 stop):       [ City C, City D ]
#                              │
#                              X   STOP HERE if k = 1! (Any further flight > k stops)
#
#
# 2. WHY DROPPING EXPENSIVE ROUTES AT THE SAME CITY IS ALWAYS SAFE:
#
#    Suppose two routes reach City X in Wave 1 (both used 1 flight):
#
#         Route A:  src ───────────> (City X)  [ Cost: $10 ]  <-- KEPT!
#         Route B:  src ──> (Y) ───> (City X)  [ Cost: $50 ]  <-- DROPPED ($50 > $10)
#
#    Why Route B can NEVER beat Route A later:
#      • Both are at the EXACT SAME city (City X)
#      • Both have the EXACT SAME remaining stops left
#      • Any future flight from City X to dst (say +$20) gives:
#          - Route A: $10 + $20 = $30  (Always cheaper!)
#          - Route B: $50 + $20 = $70  (Always $40 worse!)
#
#
# 3. THE GOLDEN RULE:
#    ┌──────────────────────────────────────────────────────────────────────┐
#    │  Keep a route ONLY IF:  new_cost < min_cost[next_city]               │
#    │  Stop expanding AFTER:  k + 1 waves (k intermediate stops)           │
#    └──────────────────────────────────────────────────────────────────────┘
# ================================================================================

# Input:
#   n = 4, src = 0, dst = 3, k = 1 (Max 1 intermediate stop = 2 flights max)
#   flights = [, [0, 2, 50], [1, 2, 5], [2, 3, 20] ]
#
# Visual Flight Map:
#           $5                $5                $20
#    (0) --------> (1) --------> (2) --------> (3)
#     |                           ^
#     └────────── $50 ────────────┘
# 0 -> 2 -> 3 = $50 + $20 = $70 (1 stop — VALID)
# 0 -> 1 -> 2 -> 3 = $5 + $5 + $20 = $30 (2 stops — ILLEGAL because k = 1)

#
# Another
# Input:
#   n = 5, src = 0, dst = 3, k = 2 (Max 2 intermediate stops = 3 flights max)
#   flights = [, [1, 2, 10], [2, 3, 10],   # Path A (2 stops -> VALID: $30),                           # Path B (1 stop  -> VALID: $50, via 0->2->3 = $60),  [4, 1, 1]                 # Path C (3 stops -> INVALID: 0->4->1->2->3 = $22, too many stops!)
#   ]
#
# Visual Map:
#                $10               $10               $10
#        (0) ----------> (1) ------------> (2) ------------> (3)
#        | \              ^                 ^
#    $1  |  \             | $1              |
#        v   \            |                 |
#       (4) --+-----------┘                 |
#             └───────────── $50 ───────────┘
# 0 -> 2 -> 3 (1 intermediate stop <= 2) → VALID — Cost: $50 + $10 = $60
# 0 -> 1 -> 2 -> 3 (2 intermediate stops <= 2) → VALID — Cost: $10 + $10 + $10 = $30
# 0 -> 4 -> 1 -> 2 -> 3 (3 intermediate stops > 2) → INVALID — Cost: $1 + $1 + $10 + $10 = $22
# ================================================================================
#   WAVE-BY-WAVE ASCII TRACE (n = 5, src = 0, dst = 3, k = 2 stops = 3 flights)
# ================================================================================
#
# Visual Map:
#                $10               $10               $10
#        (0) ----------> (1) ------------> (2) ------------> (3)
#        | \              ^                 ^
#    $1  |  \             | $1              |
#        v   \            |                 |
#       (4) --+-----------┘                 |
#             └───────────── $50 ───────────┘
#
# Tuple: (city, cost_so_far, path_so_far) **
# adjacency_graph:
#  Drawer (City)    Outgoing Flights: (next_city, price)
#           -----------------------------------------------------
#           graph[0]  --->   [ (1, $10), (2, $50), (4, $1) ]
#           graph[1]  --->   [ (2, $10) ]
#           graph[2]  --->   [ (3, $10) ]
#           graph[3]  --->   [ ]
#           graph[4]  --->   [ (1, $1) ]
#
# --------------------------------------------------------------------------------
# START (0 flights taken, stops = 0)
# --------------------------------------------------------------------------------
#   Queue:
#     1. (city=0, cost=$0, path=)
#
#   min_cost table:
#     city 0: $0  |  city 1: inf  |  city 2: inf  |  city 3: inf  |  city 4: inf
#
# --------------------------------------------------------------------------------
# WAVE 1 -> Flight #1 (0 intermediate stops used)
# --------------------------------------------------------------------------------
#   POP (city=0, cost=$0, path=):
#     • Fly 0 -> 4 ($1):   $0 + $1  = $1  < inf  --> min_cost[4] = $1,  PUSH (city=4, cost=$1,  path=[0, 4])
#     • Fly 0 -> 1 ($10):  $0 + $10 = $10 < inf  --> min_cost[1] = $10, PUSH (city=1, cost=$10, path=[0, 1])
#     • Fly 0 -> 2 ($50):  $0 + $50 = $50 < inf  --> min_cost[2] = $50, PUSH (city=2, cost=$50, path=[0, 2])
#
#   Queue at end of Wave 1:
#     1. (city=4, cost=$1,  path=[0, 4])
#     2. (city=1, cost=$10, path=)
#     3. (city=2, cost=$50, path=[0, 2])
#
#   min_cost table:
#     city 0: $0  |  city 1: $10  |  city 2: $50  |  city 3: inf  |  city 4: $1
#
# --------------------------------------------------------------------------------
# WAVE 2 -> Flight #2 (1 intermediate stop used)
# --------------------------------------------------------------------------------
#   POP (city=4, cost=$1, path=[0, 4]):
#     • Fly 4 -> 1 ($1):   $1 + $1 = $2 < $10    --> min_cost[1] = $2,  PUSH (city=1, cost=$2,  path=[0, 4, 1])
#
#   POP (city=1, cost=$10, path=):
#     • Fly 1 -> 2 ($10):  $10 + $10 = $20 < $50 --> min_cost[2] = $20, PUSH (city=2, cost=$20, path=[0, 1, 2])
#
#   POP (city=2, cost=$50, path=[0, 2]):
#     • Fly 2 -> 3 ($10):  $50 + $10 = $60 < inf --> min_cost[3] = $60, PUSH (city=3, cost=$60, path=[0, 2, 3])
#                                                    [VALID PATH #1 FOUND: cost=$60, path=[0, 2, 3]]
#
#   Queue at end of Wave 2:
#     1. (city=1, cost=$2,  path=)
#     2. (city=2, cost=$20, path=[0, 1, 2])
#     3. (city=3, cost=$60, path=[0, 2, 3])
#
#   min_cost table:
#     city 0: $0  |  city 1: $2  |  city 2: $20  |  city 3: $60  |  city 4: $1
#
# --------------------------------------------------------------------------------
# WAVE 3 -> Flight #3 (2 intermediate stops used -> LAST ALLOWED WAVE FOR k = 2!)
# --------------------------------------------------------------------------------
#   POP (city=1, cost=$2, path=):
#     • Fly 1 -> 2 ($10):  $2 + $10 = $12 < $20  --> min_cost[2] = $12, PUSH (city=2, cost=$12, path=[0, 4, 1, 2])
#
#   POP (city=2, cost=$20, path=[0, 1, 2]):
#     • Fly 2 -> 3 ($10):  $20 + $10 = $30 < $60 --> min_cost[3] = $30, PUSH (city=3, cost=$30, path=[0, 1, 2, 3])
#                                                    [VALID PATH #2 FOUND: cost=$30, path=[0, 1, 2, 3] -> NEW BEST!]
#
#   POP (city=3, cost=$60, path=[0, 2, 3]):
#     • No outgoing flights.
#
#   Queue at end of Wave 3:
#     1. (city=2, cost=$12, path=[0, 4, 1, 2])   <-- Needs 1 more flight (3 stops) to reach 3 -> BLOCKED!
#     2. (city=3, cost=$30, path=[0, 1, 2, 3])
#
#   min_cost table:
#     city 0: $0  |  city 1: $2  |  city 2: $12  |  city 3: $30  |  city 4: $1
#
# --------------------------------------------------------------------------------
# STOP! `stops` becomes 3 (> k = 2), so the while loop ends immediately.
# --------------------------------------------------------------------------------
#   Final Output:
#     min_cost = $30
#     best_path = [0, 1, 2, 3]
# ================================================================================
#


# ==============================================================================
# PROBLEM: Cheapest Flights Within K Stops (LeetCode 787)
# ==============================================================================
# Input:
#   flights = [[0, 1, 2], [0, 3, 10], [1, 2, 1], [2, 3, 3]]  # [from, to, price]
#   n = 4                                                    # 4 cities: 0, 1, 2, 3
#   src = 0                                                  # Start at city 0
#   dst = 3                                                  # Goal: reach city 3
#   k = 1                                                    # Max 1 intermediate stop (= 2 flights max)
#
# Output: 10
#   (Why 10? The $6 detour 0 -> 1 -> 2 -> 3 needs 2 stops, which exceeds k = 1!
#    So the direct $10 flight 0 -> 3 with 0 stops is the cheapest valid route.)
#
#
# Visual Graph (Directed + Weighted, 0-indexed):
#            $2               $1
#    (0) ----------> (1) ----------> (2)     NORMAL DIJKSTRA: 0 -> 1 -> 2 -> 3 ($6) -> WRONG! (2 stops > k=1)
#     |                               |      WAVE BFS (k=1):  0 -> 3 ($10)          -> RIGHT! (0 stops <= k=1)
#     | $10 (0 stops -> VALID!)       | $3
#     v                               v
#    (3) <────────────────────────────┘
#
#
# Adjacency List (`graph`):
#   graph = [
#       [(1, 2), (3, 10)],  # 0 -> 1 ($2), 3 ($10)
#       [(2, 1)],           # 1 -> 2 ($1)
#       [(3, 3)],           # 2 -> 3 ($3)
#       []                  # 3 -> none
#   ]
#
#
# Step-by-Step Wave Trace (k = 1 means we run Wave 0 and Wave 1, then STOP):
#
#   Start (0 flights taken):
#     Queue:    [ (city 0, $0) ]
#     min_cost: [ $0, inf, inf, inf ]
#
#   Wave 0 -> Flight #1 (0 stops used):
#     • Pop (city 0, $0):
#         -> Fly to 1 ($0 + $2 = $2 < inf)  -> update min_cost[1] = $2,  push (1, $2)
#         -> Fly to 3 ($0 + $10 = $10 < inf)-> update min_cost[3] = $10, push (3, $10)
#     Queue:    [ (city 1, $2), (city 3, $10) ]
#     min_cost: [ $0, $2, inf, $10 ]
#     stops becomes 1 (still <= k=1, so continue!)
#
#   Wave 1 -> Flight #2 (1 stop used):
#     • Pop (city 1, $2):
#         -> Fly to 2 ($2 + $1 = $3 < inf)  -> update min_cost[2] = $3,  push (2, $3)
#     • Pop (city 3, $10):
#         -> No outgoing flights
#     Queue:    [ (city 2, $3) ]
#     min_cost: [ $0, $2, $3, $10 ]
#     stops becomes 2 (> k=1 -> WHILE LOOP STOPS! City 2 never gets to fly to City 3!)
#
#   Result -> Return min_cost[3] = 10!
# ==============================================================================

from collections import deque

class Solution:
    def findCheapestPrice(
        self, n: int, flights: list[list[int]], src: int, dst: int, k: int
    ) -> int:
        # 1. Build a 0-indexed filing cabinet (indices 0 to n - 1 are cities)
        #    Each drawer stores pairs of (next_city, flight_price)
        graph = [[] for _ in range(n)]
        for from_city, to_city, price in flights:
            graph[from_city].append((to_city, price))

        # 2. Set up Wave-BFS trackers:
        #    - min_cost: cheapest price found so far to reach each city
        #    - queue:    waiting line storing (curr_city, cost_so_far)
        #    - stops:    counts how many intermediate stops we have used
        min_cost = [float("inf")] * n
        min_cost[src] = 0
        queue = deque([(src, 0)])
        stops = 0

        # 3. Process flight by flight (1 wave = 1 flight; k stops = k + 1 flights max)
        while queue and stops <= k: # for each city
            # Freeze current wave size so we only process cities at the current stop count
#             why we need for inside while -- isnt that what while is suppose to do?
#             No—while queue: on its own runs one single item at a time without ever pausing between waves.
#                (0) ---> (1)
#                 |
#                 +-----> (2) ---> (3)
#              Start:  Queue = [ 0 ], stops = 0
#              Loop 1: Pop 0 -> push 1, 2.   stops += 1 (stops = 1)
#              Loop 2: Pop 1 -> nothing.     stops += 1 (stops = 2)  <-- BUG! Still on 1st flight,
#              Loop 3: stops = 2 (> k=1) -> WHILE LOOP EXITS EARLY!       but `stops` already hit 2!
#                      City 2 never even got popped, so City 3 is NEVER reached!


            for _ in range(len(queue)): # for each city with k legs
                curr_city, curr_cost = queue.popleft()

                # Check all outgoing flights from curr_city
                for next_city, flight_price in graph[curr_city]:
                    new_cost = curr_cost + flight_price

                    # Only enqueue if this route beats the best price seen so far for next_city
                    if new_cost < min_cost[next_city]:
                        min_cost[next_city] = new_cost
                        queue.append((next_city, new_cost))

            stops += 1

        # 4. Return cheapest valid price to dst, or -1 if unreachable within k stops
        if min_cost[dst] != float("inf"):
            return min_cost[dst]
        return -1


# --- Quick Verification ---
if __name__ == "__main__":
    sol = Solution()

    # Test 1: 4-city example
    flights_1 = [[0, 1, 2], [0, 3, 10], [1, 2, 1], [2, 3, 3]]
    print("4-city (k = 1 stop):", sol.findCheapestPrice(4, flights_1, 0, 3, 1))   # Output: 10
    print("4-city (k = 2 stops):", sol.findCheapestPrice(4, flights_1, 0, 3, 2))  # Output: 6

    # Test 2: 5-city example (blocks 3-stop $22 route, picks 2-stop $30 route)
    flights_2 = [[0, 1, 10], [1, 2, 10], [2, 3, 10], [0, 2, 50], [0, 4, 1], [4, 1, 1]]
    print("5-city (k = 2 stops):", sol.findCheapestPrice(5, flights_2, 0, 3, 2))  # Output: 30



# class Solution:
#     def findCheapestPriceWithPath(
#         self, n: int, flights: list[list[int]], src: int, dst: int, k: int
#     ) -> tuple[int, list[int]]:
#         # 1. Build a 0-indexed filing cabinet (indices 0 to n - 1 are cities)
#         graph = [[] for _ in range(n)]
#         for from_city, to_city, price in flights:
#             graph[from_city].append((to_city, price))
#
#         # 2. Set up Wave-BFS trackers (now including path_so_far):
#         min_cost = [float("inf")] * n
#         min_cost[src] = 0
#         best_path = []
#
#         # Queue stores: (curr_city, cost_so_far, path_so_far)
#         queue = deque([(src, 0, [src])])
#         stops = 0
#
#         # 3. Process flight by flight (k stops = k + 1 flights max)
#         while queue and stops <= k:
#             for _ in range(len(queue)):
#                 curr_city, curr_cost, path_so_far = queue.popleft()
#
#                 for next_city, flight_price in graph[curr_city]:
#                     new_cost = curr_cost + flight_price
#
#                     if new_cost < min_cost[next_city]:
#                         min_cost[next_city] = new_cost
#                         new_path = path_so_far + [next_city]
#                         queue.append((next_city, new_cost, new_path))
#
#                         # Save the winning path whenever destination improves
#                         if next_city == dst:
#                             best_path = new_path
#
#             stops += 1
#
#         if min_cost[dst] != float("inf"):
#             return min_cost[dst], best_path
#         return -1, []
#
#
# # --- Quick Verification ---
# if __name__ == "__main__":
#     sol = Solution()
#     flights = [[0, 1, 10], [1, 2, 10], [2, 3, 10], [0, 2, 50], [0, 4, 1], [4, 1, 1]]
#     print(sol.findCheapestPriceWithPath(5, flights, 0, 3, 2))
#     # Output: (30, [0, 1, 2, 3])