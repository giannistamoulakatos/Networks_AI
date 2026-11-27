# Search Algorithms: BFS, Dijkstra and A*

Assignment (Part 1) for the **Artificial Intelligence** course, written in Python. It builds a
weighted network and runs three path-finding algorithms on it:

- **BFS** (Breadth-First Search)
- **Dijkstra's algorithm**
- **A\*** (A-star)

For each algorithm the program measures the **number of hops**, the **total distance** and the
**running time**, and compares them in a chart.

> Part of the code was provided by the course instructor, part was written with the help of ChatGPT and part was written by us.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![NetworkX](https://img.shields.io/badge/NetworkX-graphs-orange)
![Status](https://img.shields.io/badge/status-coursework-lightgrey)

## Table of Contents

- [Overview](#overview)
- [Technologies](#technologies)
- [Repository Structure](#repository-structure)
- [How It Works](#how-it-works)
- [Getting Started](#getting-started)
- [Output](#output)
- [Known Issues](#known-issues)
- [Author](#author)

## Overview

The goal of the first part is to find out **how many hops** each algorithm makes and **what
total distance** it travels when searching for a path from a source node to a target node.

The test network is a complete graph of **50 nodes**. Every edge gets a random integer weight
between 1 and 10. The search always starts at node `0` and ends at node `49`.

## Technologies

- **Python 3**
- **[NetworkX](https://networkx.org/)** for the graph
- **Matplotlib** for the drawings
- **NumPy** for the chart
- Standard library: `collections.deque`, `heapq`, `random`, `time`

## Repository Structure

```
.
├── assigment_part1_AI.py   # Graph creation, the three algorithms, timing and charts
└── README.md
```

## How It Works

| Algorithm | Function | What it does |
|-----------|----------|--------------|
| BFS | `BFS(G, root, target)` | Explores the graph level by level with a queue and records the parent of each node. It ignores edge weights |
| Dijkstra | `Dijkstra(graph, source)` | Computes the shortest distance from the source to every node, using the edge weights |
| A* | `Alpha_Star(G, start, goal, heuristic)` | Best-first search guided by a heuristic, `euclidian_Dist`, which uses the node positions of a spring layout |

The main program:

1. creates the complete graph and assigns random weights,
2. draws the network,
3. runs each algorithm and measures its time with `time.time()`,
4. prints the distance, time and hops of each algorithm,
5. plots a bar chart that compares the total distance and the hops of the three algorithms.

## Getting Started

### Prerequisites

- Python 3.8 or newer

```bash
pip install networkx matplotlib numpy
```

### Run

```bash
python assigment_part1_AI.py
```

The first plot (the network) must be closed before the program continues.

## Output

- **Console:** one line per algorithm with its distance, time and hops.
- **Network drawing:** the 50-node graph.
- **Bar chart:** total distance and hops for BFS, Dijkstra and A*.

The edge weights are random and no seed is set, so the numbers change on every run.

## Known Issues

A code review found problems that affect the results:

- **Dijkstra uses a plain queue.** It uses `deque` (first in, first out) instead of a priority queue such as `heapq`. It still reaches correct distances, but it is not the usual Dijkstra algorithm and can be slower.
- **A\* is not guaranteed to be optimal.** The heuristic adds a constant `+10` and works on the coordinates of a spring layout, which have nothing to do with the edge weights, so it can overestimate the real cost. Also, `total_distance` adds up the weight of every edge that was relaxed, not the cost of the final path (that would be `g_score[goal]`). The function `reconstruct_path` is never used.
- **BFS ignores the weights.** Its "distance" in the chart is `len(parent)`, the number of nodes discovered, and not a path length. The `break` leaves only the inner loop, so the search continues after the target is found.
- **The printed values are not numbers in the first output block.** `BFS` and `Dijkstra` return dictionaries (parents and distances), and the first `print` lines show those dictionaries as the "Distance" and "Hoops".
- **The hop counts mean different things.** BFS counts discovered nodes, A* counts expanded nodes, and Dijkstra's value is the number of nodes in the graph (`len(dist)`). The chart therefore does not compare like with like.
- **The test graph is trivial.** In a complete graph every node is a neighbour of every other, so the target is one hop away. A sparser graph would show the differences between the algorithms. The variable `rc` is used only for the node size in the drawing.
- The word "hops" is spelled `hoops` in the code and output.

## Author

**Giannis Stamoulakatos** – [@giannistamoulakatos](https://github.com/giannistamoulakatos)
