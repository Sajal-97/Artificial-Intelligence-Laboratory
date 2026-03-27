import random
import time
from action_perception.perception import Perception
from performance.performance import Performance

class Actuator:
    MOVES = {
        "UP": (-1, 0),
        "DOWN": (1, 0),
        "LEFT": (0, -1),
        "RIGHT": (0, 1)
    }
    
    def __init__(self, env):
        self.env = env
        self.perception = Perception()
        self.performance = Performance()
        self.path = []
        self.r, self.c = self._random_start()

    def _random_start(self):
        while True:
            r = random.randint(1, self.env.size - 2)
            c = random.randint(1, self.env.size - 2)
            if self.env.grid[r][c] not in [2, 3]: 
                return r, c

    def random_move(self):
        return random.choice(list(self.MOVES.keys()))

    def execute(self, move, r, c):
        dr, dc = self.MOVES[move]
        return r + dr, c + dc

    def collect(self):
        if self.env.grid[self.r][self.c] == 1:
            self.env.grid[self.r][self.c] = 0
            self.performance.record_collection()

    def move(self):
        move_name = self.random_move()
        nr, nc = self.execute(move_name, self.r, self.c)
        
        while not self.env.is_valid(nr, nc) or self.env.grid[nr][nc] == 2:
            move_name = self.random_move()
            nr, nc = self.execute(move_name, self.r, self.c)

        if self.env.grid[nr][nc] == 3:
            print("Encountered human at:(", nr, ", ", nc, ")")
            self.performance.record_human_encounter()
            
            shortest_paths = self.perception.find_shortest_paths_to_nearest_object(self.env, self.r, self.c, self.MOVES)
            
            if shortest_paths:
                chosen_path = random.choice(shortest_paths)
                nr, nc = chosen_path[0] 
                print("Selected path: ", chosen_path)
                avoided_count = len(shortest_paths) - 1
                self.performance.record_path_decision(avoided_count)
            else:
                nr, nc = self.r, self.c 

        self.r, self.c = nr, nc
        self.performance.record_step(self.r, self.c)
        print("Moved to: (", nr, ", ", nc, ")")
        self.path.append((self.r, self.c))
        self.collect()

    def run(self):
        while not self.env.is_boundary(self.r, self.c):
            self.move()