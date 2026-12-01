"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """

    index = {}
    duplicates = []
    seen_duplicates = set()

    for record in records:
        value = record[key]
        if value not in index:
            index[value] = record
        elif value not in seen_duplicates:
            duplicates.append(value)
            seen_duplicates.add(value)

    return index, duplicates


# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """
    length = len(items)
    if length <= 1:
        return list(items)
    
    mid = length // 2
    left = merge_sort(items[:mid], key = key)
    right = merge_sort(items[mid:], key = key)

    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i+=1
        else:
            merged.append(right[j])
            j+=1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    low = 0
    high = len(sorted_items)

    while low < high:
        mid = (low+high) // 2
        if key(sorted_items[mid]) < target:
            low = mid + 1
        else:
            high = mid
    return low



# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""
        arr = self._a
        newValue = (priority, self._count, item)
        arr.append(newValue)

        i = len(arr) - 1
        parent = (i - 1) // 2
        while i > 0 and arr[i][:2] < arr[parent][:2]:
            temp = arr[i]
            arr[i] = arr[parent]
            arr[parent] = temp
            i = parent
            parent = (i - 1) // 2

        self._count += 1   

    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        arr = self._a
        if not arr:
            raise IndexError("Heap is empty")

        priority, counter, item = arr[0]
        return (priority, item)

    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""
        arr = self._a
        if not arr:
            raise IndexError("Heap is empty")

        priority, counter, item  = arr[0]
        arr[0] = arr[len(arr) -1]
        arr.pop()

        i = 0
        child1 = 2*i + 1
        child2 = 2*i + 2
        while child1 < len(arr):
            smallest = child1
            if child2 < len(arr) and arr[child1][:2] >= arr[child2][:2]:
                smallest = child2

            if arr[i][:2] <= arr[smallest][:2]:
                break

            temp = arr[i]
            arr[i] = arr[smallest]
            arr[smallest] = temp
            i = smallest
            child1 = 2*i + 1
            child2 = 2*i + 2
        return (priority, item)



# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_ids, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """
    
    # ===== Calc Value to Weight Ratios =====
    ratios = []     # Stores each item's ratio and the item itself
    for item in items:
        ratio = item["value"] / item["weight"]      # Calculate value per weight
        ratios.append((ratio, item))          # Store the ratio with its item
        
    # ===== Sort by Ratio, Highest First =====
     # Negative ratio makes ascending merge_sort put highest ratios first
    ratios = merge_sort(ratios, key=lambda x: -x[0])
    
    # ===== Select Items that fit =====
    chosen_ids   = []   # Stores the IDs of selected items
    total_value  = 0    # Tracks the total value of selected items
    total_weight = 0    # Tracks the total weight of selected items
    
    for ratio, item in ratios:
         # Check whether adding this item would exceed the capacity
        if total_weight + item["weight"] <= capacity:
            chosen_ids.append(item["id"])   # Add the item's ID
            total_value += item["value"]    # Add the item's value
            total_weight += item["weight"]  # Add the item's weight
            
    return chosen_ids, total_value, total_weight

    raise NotImplementedError("Part 4: greedy_select")


# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    
    # ===== Get Number of Items =====
    n = len(items)  # count how many items are available
    
    # ===== Create the DP Table =====
    best = [[0] * (capacity +1) for i in range(n + 1)]
    
    # ===== Fill the DP Table =====
    for i in range(1, n + 1):
        weight = items[i - 1]["weight"] # get the current item's weight
        value  = items[i - 1]["value"]  # gets the current items value
        
        for c in range(capacity + 1):
            best[i][c] = best[i - 1][c] # start by skipping the item
            
            # check if the current item fits
            if weight <= c:
                take = best[i - 1][c - weight] + value
                
                # keep the better choice: take or skip
                if take > best[i][c]:
                    best[i][c] = take
    
    # ===== Find whihc items were selected =====
    chosen_ids = []
    total_weight = 0
    c = capacity
    
    for i in range(n, 0, -1):
        # check if the current item was included
        if best[i][c] != best[i - 1][c]:
            chosen_ids.append(items[i - 1]["id"])
            total_weight += items[i - 1]["weight"]
            c -= items[i - 1]["weight"]
            
    # ===== restore og item order =====
    chosen_ids.reverse()
    
    # ===== return results =====
    total_value = best[n][capacity]
    
    return chosen_ids, total_value, total_weight

    raise NotImplementedError("Part 5: dp_select")


# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    
    # ===== Initialize BFS =====
    queue = deque([start])  # add the starting node to the queue
    distances = {start: 0}  # starting node has 0 hops
    
    # ===== Explore the Graph =====
    while queue:
        current = queue.popleft()   # remove the 1st node from the queue
        
        # check every neighbor connected to the current node
        for neighbor, weight in graph.get(current, []):
            
            # skip the road if it's blocked in either direction
            if blocked_edge is not None:
                if (current, neighbor) == blocked_edge or (neighbor, current) == blocked_edge:
                    continue
            
            # on;y visit nodes we haven't visisted before
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)  # add the neighbor to the queue
                
    return distances 

    raise NotImplementedError("Part 6: bfs_reachable")


def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    
    # ===== Initialize Dictationaries and Heap =====
    dist = {start: 0}       # starting node has a distance of 0
    prev = {start: None}    # starting node has no previous node
    heap = MinHeap()        # created the priority queue
    heap.push(0, start)     # add the starting node with priority 0
    
    # ===== Fins the Shortest Paths =====
    while len(heap) > 0:
        distance, current = heap.pop()  # get the node with the smallest distance
        
        # skip outdated entries in the heap
        if distance != dist[current]:
            continue
        
        # check every neighbor of the current node
        for neighbor, weight in graph.get(current, []):
            new_distance = distance + weight    # calcs the new distance
            
            # checks if this path is shorter
            if neighbor not in dist or new_distance < dist[neighbor]:
                dist[neighbor] = new_distance   # update shortest distance
                prev[neighbor] = current    # record the previous node
                heap.push(new_distance, neighbor)   #add updated path to heap
                
    return dist, prev
 
    raise NotImplementedError("Part 6: dijkstra")


def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """
    
    # ===== Initialize Union Find =====
    parent = {} # stores each node's parent
    rank   = {} # stores the rank of each node
    
    for node in nodes:
        parent[node] = node # each node starts as its own parent
        rank[node]   = 0    # each node starts with rank 0
        
    # ===== Find Root of A Component =====
    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])   # compress the path
        return parent[node]
    
    # ===== Join 2 Components =====
    def union(u, v):
        root_u = find(u)    # find the root of the first node
        root_v = find(v)    # find the root of the second node
        
        # check if both nodes are already connected
        if root_u == root_v:
            return False
        
        # attach the shorter tree under the taller tree
        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v
            
        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u
            
        else:
            parent[root_v] = root_u
            rank[root_u] += 1
        
        return True
    
    # ===== Sort Edges By Cost =====
    edges = merge_sort(edges, key=lambda edge: edge[2])
    
    # ===== Build the Minimum Spanning Tree =====
    tree_edges = []
    total_cost = 0
    
    for u, v, cost in edges:
        # add the edge only if it connects separate components
        if union(u, v):
            tree_edges.append((u, v, cost))
            total_cost += cost
            
            # stop when all nodes are connected
            if len(tree_edges) == len(nodes) - 1:
                break
    
    return tree_edges, total_cost

    raise NotImplementedError("Part 6: mst_kruskal")


# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    if not pattern:
        return []

    # lps table
    m = len(pattern)
    fail = [0] * m
    length = 0 # length of current matched prefix
    for i in range(1, m):
        while length > 0 and pattern[i] != pattern[length]:
            length = fail[length - 1]
        if pattern[i] == pattern[length]:
            length += 1
        fail[i] = length

    # kmp search
    n = len(text)
    matches = []
    j = 0 # matched characters
    for i in range(len(text)):
        while j > 0 and text[i] != pattern[j]:
            j = fail[j-1]
        if text[i] == pattern[j]:
            j += 1
        if j == m:
            matches.append(i - m + 1)
            j = fail[j-1]
    return matches

        


# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    if not stops:
        return ([start], 0)

    best_order = None
    best_cost = float('inf')

    for perm in permutations(stops):
        order = [start, *perm]
        cost = tour_cost(order, dist)
        if cost < best_cost:
            best_cost = cost
            best_order = order

    return (best_order, best_cost)


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    if not stops:
        return ([start], 0)

    unvisited = list(stops)
    order = [start]
    while unvisited:
        curr = order[-1]
        nearest = min(unvisited, key=lambda stop: dist[curr][stop])
        order.append(nearest)
        unvisited.remove(nearest)

    best_cost = tour_cost(order, dist)

    n = len(order)
    improved = True
    while improved:
        improved = False
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                candidate = order[:i] + order[i:j + 1][::-1] + order[j + 1:]
                candidate_cost = tour_cost(candidate, dist)
                if candidate_cost < best_cost:
                    order = candidate
                    best_cost = candidate_cost
                    improved = True
                    break
            if improved:
                break

    return (order, best_cost)


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best
