# CPSC 335 Final Project Report

Export this file as a PDF named `Report_<Theme>_<LastName1>_<LastName2>.pdf` and submit it on Canvas.

## 1. Team and project
- Project option: ShipSmart
- Student A (Parts 1, 2, 3, 7):
- Student B (Parts 4, 5, 6): Emily Merino
- Why we chose this project (2-3 sentences):
We chose ShipSmart because we were interested in how algorithms can improve package delivery and planning. We also liked that the project allowed us to compare different algorithms and see how they perform when solving the same problem.

## 2. Links
- Live app (Streamlit Community Cloud): https://
- GitHub repository: https://github.com/Ll1370/ShipSmart

## 3. Self-check result
Paste a screenshot of `python check_project.py` (the summary lines).

![Self-check results](self_check.png)

## 4. Big-O table
| Part | Function | Time complexity | One sentence: why |
|---|---|---|---|
| 1 | build_index | | |
| 2 | merge_sort | | |
| 2 | lower_bound | | |
| 3 | MinHeap.push / pop | | |
| 4 | greedy_select | O(n log n) |It sorts the items by thier value-to-weight ratios. |
| 5 | dp_select | O(n * C) | It fills a table with n rows and C + 1 columns. |
| 6 | bfs_reachable | O(V + E) | It visits each vertex and edge at most once. |
| 6 | dijkstra | O((V + E) log V) | it uses a minheap tp process vertices by distance. |
| 6 | mst_kruskal | O(E log E) | It sorts the edges by cost before checking connections. |
| 7 | kmp_search | | |
| 8 | tour_brute_force | | |
| 8 | tour_heuristic | | |

## 5. Doubling test (Speed report tab)
Run the doubling test for TWO functions. For each, paste the table (or a screenshot) and answer:

Tables:
![Merge Sort Doubling Test](merge_sort_test.png)
![DP Select Doubling Test](dp_select_test.png)

- What ratio do you see when n doubles?

Merge Sort: When the input size doubles, the execution time increases about 2 times, with ratios ranging from ####. #####

DP Select: When the input size doubles, the execution time increases by about 2 times, with the ratios ranging from #####

- Does it match your Big-O? If not, why might that be?

Merge Sort: Yes, this matches O(n log n) because the execution time increases at a rate close to the expected growth of merge sort.

DP Select: Yes, this matches O(n * C) because the execution time roughly doubles when the input size doubles, assuming the capacity stays the same.


## 6. Greedy vs dynamic programming
Using your app, describe one setting where greedy loses to DP. Give the numbers from both, and explain in your own words why greedy's choice was worse.

With a van weight limit of 40 kg, Greedy achieved a delivery value of 203, while DP achieved 214. Greedy loses to DP because it selects items based on their value-to-weight ratios, while DP considers different combinations of items to find the best result without exceeding the weight limit. DP found a better combination and achieved 11 more points than Greedy.

## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds on your laptop?
- In one example, how far was the heuristic from the exact answer?
- In 2-3 sentences: why can't we use brute force for 50 stops?

## 8. Limitations
Two limitations of your app or of the simulated data.

1. The app uses simulated delivery data, so the results may not always reflect real-world delivery situations.

2. The app uses simplified assumptions about package weights, delivery values, and vehicle capacity, which may not account for all real delivery constraints.

## 9. Contributions
Each student writes 2-3 sentences on what they built and tested.



I (Emily) worked on Parts 4, 5, and 6 of the project. I implemented the greedy selection algorithm, dynamic programming selection algorithm, and graph algorithms, including BFS, Dijkstra's algorithm, and Kruskal's algorithm. I also tested my functions to make sure they worked correctly with the project.