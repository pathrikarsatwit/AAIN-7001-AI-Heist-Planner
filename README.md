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