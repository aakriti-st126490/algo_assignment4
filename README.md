# Assignment 4: Graph Optimization, Greedy Methods, and Dynamic Programming

## Overview

This repository contains implementations and analysis for **Assignment 4**, covering:

* Graph Traversal (BFS, DFS)
* Shortest Path Algorithms (Dijkstra, Bellman–Ford, Floyd–Warshall)
* Minimum Spanning Tree (Prim’s Algorithm)
* Greedy Scheduling
* Dynamic Programming (Weighted Interval Scheduling)

All algorithms are implemented **from scratch in Python**, following assignment constraints.

---

## Project Structure

algo-assign4/
│
├── b1_bfs.py              # BFS (unweighted shortest path)
├── b2_dfs.py              # DFS
├── b3_shortest_paths.py   # Dijkstra + Bellman-Ford
├── b4_fw.py               # Floyd–Warshall
├── c1_prim.py             # Prim’s MST
├── d1_greedy.py           # Greedy scheduling
├── d2_dp.py               # DP scheduling
└── README.md

---

## Requirements

* Python 3.x
* No external libraries required (only standard library)

---

## ▶ How to Run

Navigate to the project folder:

```bash
cd algo-assign4
```

---

### 🔹 Part B — Graph Algorithms

#### B1: BFS

```bash
python b1_bfs.py
```

#### B2: DFS

```bash
python b2_dfs.py
```

#### B3: Dijkstra + Bellman–Ford

```bash
python b3_db.py
```

#### B4: Floyd–Warshall

```bash
python b4_fw.py
```

---

### 🔹 Part C — MST

####  C1: Prim’s Algorithm

```bash
python c1_mst.py
```

---

### 🔹 Part D — Scheduling

####  D1: Greedy Interval Scheduling

```bash
python d1_dps.py
```

####  D2: Weighted Interval Scheduling (DP)

```bash
python d2_wis.py
```

---

##  Expected Outputs

Each script prints:

* **B1:** Hop count and paths from source
* **B2:** Discovery/finish times, edge classification
* **B3:** Shortest paths (Dijkstra & Bellman–Ford)
* **B4:** Distance matrix + example path
* **C1:** MST edges and total cost
* **D1:** Selected jobs and count
* **D2:** Maximum reward, selected jobs, DP table

---

##  Key Notes

* All algorithms are implemented **without built-in shortcuts**
* Only basic structures like:

  * `heapq`
  * `deque`
  * `defaultdict`
    are used
* Code is written for **clarity and correctness**

---


##  Author

* Name: *[Aakriti Poudel]*
* Course: ADA


---

##  Final Note

This project demonstrates:

* Proper algorithm selection
* Differences between greedy and dynamic programming approaches
* Handling edge cases like negative weights and cycles

---
