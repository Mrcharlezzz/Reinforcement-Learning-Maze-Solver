import numpy as np
from maze import Maze
from cell import Cell

def find_reachable_neighbors(maze: Maze, cell: Cell):
    neighbors = []
    for direction, (dx, dy) in maze.delta.items():
        opposite_direction = cell.wall_pairs[direction]
        neighbor_x, neighbor_y = cell.x + dx, cell.y + dy
        if (0 <= neighbor_x < maze.maze_grid.shape[0]) and (0 <= neighbor_y < maze.maze_grid.shape[1]):
            neighbor = maze.maze_grid[neighbor_x, neighbor_y]
            if not neighbor.walls[opposite_direction]:
                neighbors.append(neighbor)
    return neighbors

class Feasibility:
    def __init__(self, maze_):
        self.cells = maze_.maze_grid.shape[0] * maze_.maze_grid.shape[1]
        self.F_matrix = np.zeros(shape=[self.cells, self.cells], dtype=int)
        self.numbered_grid = np.arange(self.cells).reshape((maze_.maze_grid.shape[0], maze_.maze_grid.shape[1]))
        self.get_neighbors(maze_)

    def get_neighbors(self, maze : Maze):
        for cell in maze.maze_grid.flatten():
            neighbors = find_reachable_neighbors(maze, cell)
            for neighbor in neighbors:
                neighbor_number_in_grid = self.numbered_grid[neighbor.x, neighbor.y]
                cell_number = cell.x * maze.maze_grid.shape[1] + cell.y
                if self.F_matrix[cell_number, neighbor_number_in_grid] == 0:
                    self.F_matrix[cell_number, neighbor_number_in_grid] = 1
