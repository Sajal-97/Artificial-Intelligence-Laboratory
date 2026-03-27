import random

class CampusSimulation:
    def __init__(self, size=30):
        self.size = size 
        self.grid = [[0 for _ in range(size)] for _ in range(size)]

    def add_restricted_area(self, start_pos, end_pos):
        start_row, start_col = start_pos
        end_row, end_col = end_pos
        
        if (0 <= start_row < self.size and 
            0 <= start_col < self.size and 
            0 <= end_row < self.size and 
            0 <= end_col < self.size):
            for r in range(start_row, end_row + 1):
                for c in range(start_col, end_col + 1):
                    self.grid[r][c] = 2

    def add_random_dirt(self, probability=0.1):
        for r in range(self.size):
            for c in range(self.size):
                if self.grid[r][c] == 0:
                    if random.random() < probability:
                        self.grid[r][c] = 1

    def add_random_humans(self):
        accessible_cells = []
        for r in range(self.size):
            for c in range(self.size):
                if self.grid[r][c] != 2:
                    accessible_cells.append((r, c))
                    
        num_accessible = len(accessible_cells)
        
        percentage = 0.10
        num_humans = int(num_accessible * percentage)
        print("number of human:",num_humans,"\n")
        
        i = 0
        while i < num_humans:
            r, c = random.choice(accessible_cells)
            if self.grid[r][c] == 0:
                self.grid[r][c] = 3
                i += 1

    def get_location_lists(self, include_humans=False):
        clean, dirt, restricted, accessible, humans = [], [], [], [], []

        for r in range(self.size):
            for c in range(self.size):
                val = self.grid[r][c]
                if val != 2 and val != 3:
                    accessible.append((r, c))
                if val == 0:
                    clean.append((r, c))
                elif val == 1:
                    dirt.append((r, c))
                elif val == 2:
                    restricted.append((r, c))
                elif val == 3:
                    humans.append((r, c))

        if include_humans:
            return clean, dirt, restricted, accessible, humans
        return clean, dirt, restricted, accessible

    def is_valid(self, r, c):
        return 0 <= r < self.size and 0 <= c < self.size

    def is_boundary(self, r, c):
        return r == 0 or r == self.size - 1 or c == 0 or c == self.size - 1

    def print_grid(self):
        print(f"\n--- CAMPUS GRID ({self.size}x{self.size}) ---")
        for row in self.grid:
            print(" ".join(str(cell) for cell in row))