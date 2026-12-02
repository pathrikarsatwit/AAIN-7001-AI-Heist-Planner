import heapq
import itertools
import random
import time
from collections import deque
from statistics import mean

# Edit this list to test additional museum grid sizes.
EVALUATION_GRID_SIZES = (10, 15, 20, 50, 300,400,500)

class grid_layout:

    @classmethod
    def generate_layouts(cls, seed=None):
        rng = random.Random(seed)
        layouts = []

        for size in EVALUATION_GRID_SIZES:
            for layout_number in range(1, 21):
                layout = cls()
                layout.rows = layout.columns = size
                layout.layout_id = f"{size}x{size}-{layout_number:02d}"
                layout.generate_game_elements(rng)
                layouts.append(layout)

        return layouts

    def create_game_board(self):

        # Create an empty board
        self.grid = [
            ["." for _ in range(self.columns)]
            for _ in range(self.rows)
        ]

        # Add obstacles
        for row, column in self.obstacles:
            self.grid[row][column] = "#"

        # Add cameras and their detection zones
        for row, column in self.camera_positions:
            self.grid[row][column] = "C"

            for dc in [-1, 1]:
                new_column = column + dc

                if (0 <= new_column < self.columns - 1
                        and self.grid[row][new_column] == "."):
                    self.grid[row][new_column] = "X"

        # Add guards
        for row, column in self.guard_positions:
            self.grid[row][column] = "G"

        # Add treasure
        tr, tc = self.treasure_position
        self.grid[tr][tc] = "T"

        # Add exit
        er, ec = self.exit_position
        self.grid[er][ec] = "E"

        # Add AI agent
        ar, ac = self.ai_agent_position
        self.grid[ar][ac] = "A"

        return self.grid

    def generate_game_elements(self, rng):
        size = self.rows
        area = self.rows * self.columns
        obstacle_min = max(6, area // 24)
        obstacle_max = max(obstacle_min, area // 12)
        obstacle_count = rng.randint(obstacle_min, obstacle_max)
        camera_count = rng.randint(1, max(2, size // 5))
        guard_count = rng.randint(1, max(2, size // 5))

        # Keep the top row and rightmost column clear for a valid route.
        available_positions = [
            (row, column)
            for row in range(1, self.rows)
            for column in range(self.columns - 1)
        ]
        positions = rng.sample(
            available_positions,
            obstacle_count + camera_count + guard_count
        )

        self.obstacles = positions[:obstacle_count]
        self.camera_positions = positions[
            obstacle_count:obstacle_count + camera_count
        ]
        self.guard_positions = positions[obstacle_count + camera_count:]

        self.ai_agent_position = (0, 0)
        self.exit_position = (0, self.columns - 1)
        self.treasure_position = (self.rows - 1, self.columns - 1)

    # Print the grid
    def heist_grid(self, grid):
    # Print column headers
        print("    " + "".join(f"{c:3}" for c in range(self.columns)))
    # Print grid rows
        for r, row in enumerate(grid):
            print(f"{r:3} " + "".join(f"{cell:3}" for cell in row))

# Shared search logic for both BFS and A* search
class HeistSearch:
    def __init__(self, start, treasure, exit, grid):
        self.start = start
        self.treasure = treasure
        self.exit = exit
        self.grid = grid
        
        self.rows = len(grid)
        self.columns = len(grid[0])
        
    def is_valid(self, row, column):
        return (
            0 <= row < self.rows and
            0 <= column < self.columns and
            self.grid[row][column] not in ["C", "X", "G", "#"]
        )
        
    def expand(self, node):
        row, column, has_treasure = node
        children = []
        
        directions = [
            (-1, 0), # Up
            (1, 0), # Down
            (0, -1), # Left
            (0, 1) # Right
        ]
        
        for dr, dc in directions:
            new_row = row + dr
            new_column = column + dc
            
            if self.is_valid(new_row, new_column):
                collected = (has_treasure or (new_row, new_column) == self.treasure)
                children.append((new_row, new_column, collected))
        
        return children
    
    def is_goal(self, node):
        row, column, has_treasure = node
        return (row, column) == self.exit and has_treasure
    
    def reconstruct_path(self, parent, node):
        path = []
        
        while node is not None:
            path.append(node)
            node = parent[node]
            
        return path[::-1]

# A* Search Algorithm Implementation
class Heist_A_star(HeistSearch):

    def manhattan_distance(self, state):
        row, column, has_treasure = state

        if has_treasure:
            return (
                abs(row - self.exit[0]) +
                abs(column - self.exit[1])
            )

        distance_to_treasure = (
            abs(row - self.treasure[0]) +
            abs(column - self.treasure[1])
        )

        distance_to_exit = (
            abs(self.treasure[0] - self.exit[0]) +
            abs(self.treasure[1] - self.exit[1])
        )

        return distance_to_treasure + distance_to_exit

    def A_star(self):

        tie = itertools.count()

        start_state = (
            self.start[0],
            self.start[1],
            self.start == self.treasure
        )

        # Store: (f_cost, g_cost, tie_breaker, state)
        frontier = [
            (self.manhattan_distance(start_state),
             0, next(tie), start_state)
        ]

        best_g = {start_state: 0}
        parent = {start_state: None}

        explored = 0

        while frontier:

            _, g, _, node = heapq.heappop(frontier)

            if g > best_g.get(node, float("inf")):
                continue

            explored += 1

            if self.is_goal(node):
                path = self.reconstruct_path(parent, node)
                return path, explored

            for child in self.expand(node):

                child_g = g + 1

                if child_g < best_g.get(child, float("inf")):

                    best_g[child] = child_g
                    parent[child] = node

                    child_f = child_g + self.manhattan_distance(child)

                    heapq.heappush(
                        frontier,
                        (child_f, child_g, next(tie), child)
                    )

        return None, explored


# BFS Search Algorithm Implementation
class Heist_BFS(HeistSearch):
    def BFS(self):
        # State = (row, column, has_treasure)
        start_state = (self.start[0], self.start[1], self.start == self.treasure)

        frontier = deque([start_state])
        visited = {start_state}
        parent = {start_state: None}
        
        explored = 0

        while frontier:
            node = frontier.popleft()
            explored += 1

            if self.is_goal(node):
                path = self.reconstruct_path(parent, node)
                return path, explored

            for child in self.expand(node):
                if child not in visited:
                    visited.add(child)
                    parent[child] = node
                    frontier.append(child)

        return None, explored


# Manages the heist planning including the grid, game elements, and running the search algorithms
class HeistPlanner:

    def __init__(self, grid_layout):

        self.grid_layout = grid_layout

        # Store positions in HeistPlanner
        self.ai_agent_position = self.grid_layout.ai_agent_position
        self.treasure_position = self.grid_layout.treasure_position
        self.exit_position = self.grid_layout.exit_position

    # Display BFS path on the grid
    def show_path(self, path, original_grid, algorithm):
        grid = [row[:] for row in original_grid]
        if path:
            for row, column, has_treasure in path[1:-1]:
                if (row, column) not in [
                    self.treasure_position,
                    self.exit_position]:
                    grid[row][column] = "*"
        print(f"\nMuseum with {algorithm} Path (*):")
        self.grid_layout.heist_grid(grid)
        
    # Display the results of one search algorithm
    def display_algorithm_results(self, algorithm, path, explored, execution_time, grid):
        print(f"\n{'=' * 45}")
        print(f"{algorithm} RESULTS")
        print("=" * 45)
        
        # Check whether a path was found
        path_found = path is not None
        print(f"Path found: {'Yes' if path_found else 'No'}")
        
        if path_found:
            coordinates = [(row, column) for row, column, _ in path]
            
            # Check whehther the treasure was collected
            treasure_collected = path[-1][2]
            
            # Check whether the AI reached the exit
            reached_exit = path[-1][:2] == self.exit_position
            
            # Determine whether the heist was successful or not
            heist_successful = treasure_collected and reached_exit
            
            print("\nPath coordinates:")
            print(" -> ".join(str(position) for position in coordinates))
            
            print(f"\nTotal steps: {len(path) - 1}")
            print(f"Nodes explored: {explored}")
            print(f"Execution time: {execution_time:.6f} seconds")
            
            print(
                f"Treasure collected: "
                f"{'Yes' if treasure_collected else 'No'}"
            )
            
            print(
                f"Reached exit: "
                f"{'Yes' if reached_exit else 'No'}"
            )
            
            print(
                f"\nFinal Heist Status: "
                f"{'SUCCESSFUL' if heist_successful else 'FAILED'}"
            )
        else:
            print("Path coordinates: None")
            print("Total steps: N/A")
            print(f"Nodes explored: {explored}")
            print(f"Execution time: {execution_time:.6f} seconds")
            print("Treasure collected: No")
            print("Reached exit: No")

    # Run A* and BFS
    def run_solutions(self):
        # Create the museum grid
        grid = self.grid_layout.create_game_board()
        
        # Display museum information
        print("\n" + "=" * 45)
        print("Museum Heist Simulation")
        print("=" * 45)
        
        print(f"\nGrid size: {self.grid_layout.rows} x "
              f"{self.grid_layout.columns}")
        
        print(f"AI starting position: {self.ai_agent_position}")
        print(f"Treasure location: {self.treasure_position}")
        print(f"Exit location: {self.exit_position}")
        
        print("\nOriginal Heist Grid:")
        self.grid_layout.heist_grid(grid)
        
        # Create BFS search object
        bfs = Heist_BFS(
            start=self.ai_agent_position,
            treasure=self.treasure_position,
            exit=self.exit_position,
            grid=grid
        )

        # Create A* search object
        a_star = Heist_A_star(
            start=self.ai_agent_position,
            treasure=self.treasure_position,
            exit=self.exit_position,
            grid=grid
        )
        
        # Measure execution time for BFS
        start_time = time.perf_counter()
        bfs_path, bfs_explored = bfs.BFS()
        execution_time_bfs = time.perf_counter() - start_time

        # Measure execution time for A*
        start_time = time.perf_counter()
        a_star_path, a_star_explored = a_star.A_star()
        execution_time_a_star = time.perf_counter() - start_time

        # Display the results for BFS
        self.display_algorithm_results(
            "BFS",
            bfs_path,
            bfs_explored,
            execution_time_bfs,
            grid
        )
        
        # Display the results for A*
        self.display_algorithm_results(
            "A*",
            a_star_path,
            a_star_explored,
            execution_time_a_star,
            grid
        )

        return bfs_path

# Evaluates BFS and A* search across multiple museum layouts
class HeistEvaluator:
    def __init__(self, layouts):
        self.layouts = layouts
        self.results = []
        
    # Run both algorithms on each layout
    def evaluate_layouts(self):
        for layout in self.layouts:
            grid = layout.create_game_board()
            
            algorithms = {
                "BFS": Heist_BFS,
                "A*": Heist_A_star
            }
            
            for algorithm_name, algorithm_class in algorithms.items():
                search = algorithm_class(
                    start=layout.ai_agent_position,
                    treasure=layout.treasure_position,
                    exit=layout.exit_position,
                    grid=grid
                )
                
                # Measure execution time
                start_time = time.perf_counter()
                
                if algorithm_name == "BFS":
                    path, explored = search.BFS()
                else:
                    path, explored = search.A_star()
                
                execution_time = time.perf_counter() - start_time
                
                # Store evaluation results
                result = {
                    "layout_id": layout.layout_id,
                    "grid_size": layout.rows,
                    "algorithm": algorithm_name,
                    "success": path is not None,
                    "path_length": len(path) - 1 if path else None,
                    "nodes_explored": explored,
                    "execution_time": execution_time
                }
                
                self.results.append(result)
        
        return self.results
    
    # Calculate average metrics for each algorithm and grid size
    def calculate_metrics(self):
        summary = []
        
        for size in EVALUATION_GRID_SIZES:
            for algorithm in ("BFS", "A*"):
                group = [
                    result for result in self.results
                    if result["grid_size"] == size
                    and result["algorithm"] == algorithm
                ]
                
                successful_runs = [
                    result for result in group
                    if result["success"]
                ]
                
                total_runs = len(group)
                successful_count = len(successful_runs)
                
                # Calculate success rate
                success_rate = (
                    successful_count / total_runs * 100
                    if total_runs > 0 else 0
                )
                
                # Calculate average path length among successful runs
                average_path_length = (
                    mean(r["path_length"] for r in successful_runs)
                    if successful_runs else None
                )
                
                # Average nodes explored across all runs
                average_nodes = (
                    mean(r["nodes_explored"] for r in group)
                    if group else None
                )
                
                # Average execution time across all runs
                average_time = (
                    mean(r["execution_time"] for r in group)
                    if group else None
                )
                
                summary.append({
                    "grid_size": size,
                    "algorithm": algorithm,
                    "average_path_length": average_path_length,
                    "average_nodes_explored": average_nodes,
                    "average_execution_time": average_time,
                    "success_rate": success_rate
                })
                
        return summary
    
    # Display the evaluation summary
    def display_summary(self, summary):
        print("\n" + "=" * 78)
        print("BASELINE RESULTS - BFS")
        print("=" * 78)
        self.display_algorithm_summary(summary, "BFS")

        print("\n" + "=" * 78)
        print("A* RESULTS")
        print("=" * 78)
        self.display_algorithm_summary(summary, "A*")

    def display_algorithm_summary(self, summary, algorithm_name):
        print(
            f"{'Grid Size':<10}"
            f"{'Avg Path Length':<18}"
            f"{'Avg Nodes Explored':<20}"
            f"{'Avg Execution Time (s)':<24}"
            f"{'Success Rate (%)':<14}"
        )

        print("-" * 78)

        for result in summary:
            if result["algorithm"] != algorithm_name:
                continue

            path_length = (
                f"{result['average_path_length']:.2f}"
                if result["average_path_length"] is not None
                else "N/A"
            )

            nodes_explored = (
                f"{result['average_nodes_explored']:.2f}"
                if result["average_nodes_explored"] is not None
                else "N/A"
            )

            execution_time = (
                f"{result['average_execution_time']:.6f}"
                if result["average_execution_time"] is not None
                else "N/A"
            )

            print(
                f"{result['grid_size']}x{result['grid_size']:<6}"
                f"{path_length:<18}"
                f"{nodes_explored:<20}"
                f"{execution_time:<24}"
                f"{result['success_rate']:.2f}%"
            )

# Run the program
if __name__ == "__main__":
    
    # Generate museum layouts
    layouts = grid_layout.generate_layouts(seed=42)
    
    # Run detailed museum heist simulation
    print("\nRunning individual museum heist simulation")
    
    planner = HeistPlanner(layouts[0])
    planner.run_solutions()
    
    # Evaluate BFS & A* across all layouts
    print("\nRunning full algorithm evaluation")
    
    evaluator = HeistEvaluator(layouts)
    evaluator.evaluate_layouts()
    
    summary = evaluator.calculate_metrics()
    evaluator.display_summary(summary)