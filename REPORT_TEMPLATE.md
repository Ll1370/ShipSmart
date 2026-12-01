# CPSC 335 Final Project Report

Export this file as a PDF named `Report_ShipSmart_Lam_Merino.pdf` and submit it on Canvas.

## 1. Team and project
- Project option: ShipSmart
- Student A (Parts 1, 2, 3, 7): Lyndon Lam
- Student B (Parts 4, 5, 6): Emily Merino
- Why we chose this project (2-3 sentences):

We chose ShipSmart because we were interested in how algorithms can improve package delivery and planning. We also liked that the project allowed us to compare different algorithms and see how they perform when solving the same problem.

## 2. Links
- Live app (Streamlit Community Cloud): https://
- GitHub repository: https://github.com/Ll1370/ShipSmart

## 3. Self-check result

![Self-check results](self_check.png)

## 4. Big-O table
| Part | Function | Time complexity | One sentence: why |
|---|---|---|---|
| 1 | build_index | O(n) | It goes through the records once to build the index |
| 2 | merge_sort | O(n log n) | It repeatedly divides the list and merges the sorted halves. |
| 2 | lower_bound | O(log n) | It uses binary search to find the position. |
| 3 | MinHeap.push / pop | O(log n) | It moves elements up or down the heap to maintain the heap order. |
| 4 | greedy_select | O(n log n) | It sorts the items by their value-to-weight ratios. |
| 5 | dp_select | O(n * C) | It fills a table with n rows and C + 1 columns. |
| 6 | bfs_reachable | O(V + E) | It visits each vertex and edge at most once. |
| 6 | dijkstra | O((V + E) log V) | It uses a MinHeap to process vertices by distance. |
| 6 | mst_kruskal | O(E log E) | It sorts the edges by cost before checking connections. |
| 7 | kmp_search | O(n + m) | It searches through the text using the pattern without repeatedly checking the same characters. |
| 8 | tour_brute_force | O(n * n!) | It checks every possible order of the stops and calculates each route's cost. |
| 8 | tour_heuristic | O(n^3) | It uses nearest neighbor and 2-opt to improve the route. |

## 5. Doubling test (Speed report tab)

### merge_sort
![Merge Sort Doubling Test](merge_sort_test.png)

### dp_select
![DP Select Doubling Test](dp_select_test.png)

- What ratio do you see when n doubles?

    Merge Sort: When the input size doubles, the execution time increases about 2 times. The ratios were 2.13, 2.11, 2.14, and 2.16. Since they are all close to 2, the execution time grows at a steady rate as the input gets larger.

    DP Select: When the capacity doubles, the execution time generally increases about 2 times. The ratios were 2.78, 1.70, 2.11, and 2.05. The numbers vary a little, but most are close to 2, showing that the execution time grows as the capacity increases.

- Does it match your Big-O? If not, why might that be?

    Merge Sort: Yes, this matches O(n log n) because the execution time increases a little more than 2 times when the input size doubles. This is expected because Merge Sort takes slightly more time as the input gets larger.

    DP Select: Yes, this matches O(n * C) because the execution time generally doubles when the capacity doubles. The small differences in the ratios can happen because of variations in execution time during testing.


## 6. Greedy vs dynamic programming
Using your app, describe one setting where greedy loses to DP. Give the numbers from both, and explain in your own words why greedy's choice was worse.

With a van weight limit of 40 kg, Greedy achieved a delivery value of 203, while DP achieved 214. Greedy loses to DP because it selects items based on their value-to-weight ratios, while DP considers different combinations of items to find the best result without exceeding the weight limit. DP found a better combination and achieved 11 more points than Greedy.

## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds on your laptop?

    Brute force handled 9 stops in approximately 0.306 seconds, which is under 5 seconds.

- In one example, how far was the heuristic from the exact answer?

    With 9 stops, the heuristic found a route of 109 minutes, and brute force also found a route of 109 minutes. The difference was 0 minutes.

- In 2-3 sentences: why can't we use brute force for 50 stops?

    Brute force checks every possible order of the stops to find the shortest route. As the number of stops increases, the number of possible routes grows extremely quickly. With 50 stops, checking every possible route would take far too long.

## 8. Limitations
Two limitations of your app or of the simulated data.

1. The app uses simulated delivery data, so the results may not always reflect real-world delivery situations.

2. The app uses simplified assumptions about package weights, delivery values, and vehicle capacity, which may not account for all real delivery constraints.

## 9. Contributions
Each student writes 2-3 sentences on what they built and tested.

Lyndon worked on Parts 1, 2, 3, and 7 of the project. He implemented the index-building and searching functions, Merge Sort, the MinHeap data structure, and the KMP string-searching algorithm. He also tested his functions to make sure they worked correctly with the project.

Emily worked on Parts 4, 5, and 6 of the project. I implemented the greedy selection algorithm, dynamic programming selection algorithm, and graph algorithms, including BFS, Dijkstra's algorithm, and Kruskal's algorithm. I also tested my functions to make sure they worked correctly with the project.