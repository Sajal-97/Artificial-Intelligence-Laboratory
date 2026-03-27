from collections import deque

class Perception:
    def sense(self, env, r, c):
        surroundings = {}
        directions = {
            "UP": (r - 1, c),
            "DOWN": (r + 1, c),
            "LEFT": (r, c - 1),
            "RIGHT": (r, c + 1)
        }

        for d, (nr, nc) in directions.items():
            if env.is_valid(nr, nc):
                surroundings[d] = env.grid[nr][nc]
            else:
                surroundings[d] = None
        return surroundings

    def find_shortest_paths_to_nearest_object(self, env, start_r, start_c, moves):
        queue = deque([(start_r, start_c, [])])
        distances = {(start_r, start_c): 0}
        
        shortest_paths = []
        shortest_distance = float('inf')
        
        while queue:
            curr_r, curr_c, path = queue.popleft()
            curr_dist = len(path)
            
            if curr_dist > shortest_distance:
                break
                
            if env.grid[curr_r][curr_c] == 1 and curr_dist > 0:
                shortest_distance = curr_dist
                shortest_paths.append(path)
                continue 
                
            for r, c in moves.values():
                nr, nc = curr_r + r, curr_c + c
                
                if env.is_valid(nr, nc) and env.grid[nr][nc] not in [2, 3]:
                    new_dist = curr_dist + 1
                    
                    if new_dist <= distances.get((nr, nc), float('inf')):
                        distances[(nr, nc)] = new_dist
                        queue.append((nr, nc, path + [(nr, nc)]))
            
        print("Shortest path length:", shortest_distance)
                        
        return shortest_paths