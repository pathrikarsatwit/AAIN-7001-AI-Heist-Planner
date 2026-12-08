# AAIN-7001-AI-Heist-Planner

## Project Overview
The AI Heist Planner is a Python-based project that simulates a 2D museum heist using AI Search Algorithms. An AI-controlled thief must navigate through a museum, collect a treasure, and find the exit while avoiding obstacles and security elements such as security cameras, camera detection zones, and guards.

The project uses two search algorithms: A* Search and Breadth-First Search (BFS), to find a valid path through the museum. Both performance will be compared based on their path length, number of nodes explored, and execution time.

The museum layouts are generated through the program, with different grid sizes and randomly placed obstacles and security elements. The current simulation runs through the terminal.

## Project Objectives
- Develop a simulation of a 2D grid based museum.
- Implement A* Search and BFS algorithms for path finding.
- Find a safe path that allows the AI agent/thief to collect the treasure and exit without getting caught.
- Avoid obstacles, security cameras, camera detection zones, and guards.
- Compare the performance of A* and BFS using different metrics.
- Evaluate both algorithms across museum layouts of different sizes.

## Technologies Used
- **Python:** Main programming language
- **collections.deque** Used to implement the BFS queue
- **heapq:** Used to manage the A* priority queue
- **itertools:** Used for tie-breaking in the A* priority queue
- **time:** Used to measure algorithm execution time
- **random:** Used to generate randomized museum layouts.

## Museum Grid
The museum is represented as a 2D grid. Each cell represents a location that the agent/thief can move through or an element that may affect its path.
| Symbol |             Description            |
|--------|------------------------------------|
|    A   |           AI agent/thief           |
|    T   |               Treasure             |
|    E   |             Museum exit            |
|    #   |               Obstacle             |
|    C   |           Security camera          |
|    X   |         Camera dection zone        |
|    G   |           Security guard           |
|    .   |           Available space          |
|    *   | Path found by the search algorithm |

## Search Algorithms
### A* Search
A* explores the museum grid by prioritizing the states that appear closest to the goal. It uses a priority queue to keep track of which states to explore next, considering both the cost of the path taken so far and the estimated distance remaining to the goal. By using the manhattan distance heuristic, A* can guide the search toward the treasure and then the exit more efficiently. Because every move has the same cost and the heuristic is admissible, A* can find an optimal path when a valid path exists.

### Breadth-First Search (BFS)
BFS is an uninformed search algorithm that explores neighboring positions level by level. It uses a First-In, First-Out (FIFO) queue to keep track of the states that need to be explored.

In this project, each search state stores the thief's current row, column, and whether the treasure has been collected. BFS checks four possible movements: up, down, left, and right. It avoids obstacles and security elements and continues searching until the thief collects the treasure and reaches the exit.

BFS is used as the baseline algorithm because it finds the shortest path when every movement has the same cost.

### A* 
A* is an informed pathfinding and graph traversal algorithm that finds the shortest path from a starting point to a goal by considering both the actual cost of reaching the current position and an estimate of the remaining distance to the goal. 

In this project,, we used Manhattan distance as the heuristic function to estimate the distance between two positions on the grid. Manhattan distance calculates the estimated number of horizontal and vertical movements required to travel between two cells. First, the agent must reach and collect the treasure, and then it must navigate to the exit. To account for these objectives, each search state stores three values: the thief's current row, current column, and a Boolean value indicating whether the treasure has been collected. Before collecting the treasure, the heuristic estimates the distance from the thief's current position to the treasure, followed by the distance from the treasure to the exit. Once the treasure has been collected, the heuristic only estimates the remaining distance between the thief and the exit. This allows A* to account for the order of the objectives when evaluating possible paths.

Finally, we evaluated A* against our BFS baseline to understand how the two algorithms perform under the same testing conditions. 

## Evaluation Metrics
Both algorithms were tested using the same randomly generated museum layouts to ensure a consistent comparison.
The evaluation included seven grid sizes:
- 10x10
- 15x15
- 20x20
- 50x50
- 300x300
- 400x400
- 500x500

Twenty layouts were generated for each grid size, resulting in 140 total museum layouts. Since both BFS and A* were tested on every layout, the evaluation included 280 total algorithm executions.

The two search algorithms will be compared using the following measurements:
- **Average path length:** Numbers of movements required to collect the treasure and exit the museum.
- **Average nodes explored:** Number of states examined by each algorithm.
- **Average execution time:** The time required for each algorithm to complete its search of path.
- **Success rate:** Percentage of museum layouts where an algorithm finds a valid path.

## Results Summary

| Grid Size| Algorithm| Avg. Path Length| Avg. Nodes Explored| Avg. Time (seconds) |Success Rate|
|---|---|---|---|---|---|
|10×10| BFS| 27 |124.35 | 0.00038 | 100% |
|10×10| A* | 27 | 87.7 | 0.000433 |100% |
|15×15| BFS| 42| 298.45| 0.000677| 100%|
|15×15| A*| 42| 204.5| 0.000886| 100% |
|20×20| BFS| 57| 534.9| 0.00169 | 100% |
|20×20| A*| 57| 365.55| 0.001833| 100% |
|50×50| BFS| 147| 3,438.30| 0.009403| 100% |
|50×50| A*| 147| 2,237.85| 0.009002| 100% |
|300×300| BFS| 897| 125,687.65| 0.301035 | 100% |
|300×300| A*| 897| 80,717.85| 0.365094 | 100% |
|400×400| BFS | 1,197| 224,375.55| 0.522048 | 100% |
|400×400| A*| 1,197| 143,428.65| 0.608481| 100% |
|500×500| BFS| 1,497| 350,659.05| 0.871046 | 100% |
|500×500| A*| 1,497| 224,841.20| 1.013783| 100% |


*Table 1. Performance comparison of BFS (baseline) and A across different museum grid sizes*


The experimental results demonstrate that both BFS and A* successfully solved the museum heist navigation problem across all tested grid sizes. Both algorithms produced the same average path lengths and achieved a 100% success rate. However, A* consistently reduced the number of nodes explored, while BFS generally achieved lower execution times, particularly in the larger environments. These findings demonstrate the trade-off between reducing the search space and the additional computational overhead associated with informed search algorithms. Although A* examined fewer states, BFS proved faster in most of the larger grid experiments.


## Current Scope & Limitations
- The simution currently runs through the terminal and does not include a graphical user interface (GUI).
- Security cameras and guards are treated as fixed hazards rather than moving or actively detecting the thief.
- The current evaluation uses square grid layouts.
- The layout generator preserves a clear route through the museum. Therefore, the 100% success rate applies to the generated test layouts and does not guarantee success in every possible museum configuration.

## Future Improvements
Possible future improvements include:
- Developing a graphical user interface (GUI) to make the simulation more interactive.
- Adding moving guards and active camera detection.
- Supporting rectangular grid sizes such as 50x100 and 100x50.
- Allowing users to customize museum layouts and choose which search algorithm to run.
- Expanding the evaluation with additional layouts and obstacles arrangements.
