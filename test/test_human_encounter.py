import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from environment.environment_setup import CampusSimulation
from action_perception.action import Actuator

class TestLab4Functionality(unittest.TestCase):
    
    def setUp(self):
        self.sim = CampusSimulation(size=10)
        self.robot = Actuator(self.sim)

    def tearDown(self):
        print(f"Test Passed\n")

    def test_add_random_humans(self):
        print(".\n\nTesting Human Placement (10% of accessible area)")
        

        self.sim.add_restricted_area((1, 1), (2, 2))
        self.sim.add_random_humans()
        
        human_count = sum(row.count(3) for row in self.sim.grid)

        self.assertEqual(human_count, 9)
        print(f"Calculated: {human_count} humans placed. Expected: 9.")

    def test_nearest_object_pathfinding(self):
        print("Testing BFS Path Selection to Nearest Dirt")
        for r in range(10):
            for c in range(10):
                self.sim.grid[r][c] = 0
                
        self.robot.r, self.robot.c = 5, 5
        
        self.sim.grid[4][5] = 3
        self.sim.grid[5][8] = 1
        self.sim.grid[8][5] = 1
        
        shortest_paths = self.robot.perception.find_shortest_paths_to_nearest_object(
            self.sim, self.robot.r, self.robot.c, self.robot.MOVES
        )
        
        self.assertTrue(len(shortest_paths) >= 2)
        
        first_steps = [path[0] for path in shortest_paths]
        print(f"First steps of shortest paths: {first_steps}")
        print("Expected first steps to be either (5, 6) or (6, 5).")
        
        self.assertIn((5, 6), first_steps)
        self.assertIn((6, 5), first_steps)
        print("Shortest paths correctly identified with valid first steps.")

    def test_human_encounter_counters(self):
        print("Testing Performance Counters Update")
        self.robot.r, self.robot.c = 5, 5
        
        self.sim.grid[4][5] = 3
        self.sim.grid[5][6] = 1
        self.sim.grid[6][5] = 1
        
        self.assertEqual(self.robot.performance.humans_encountered, 0)
        print("Initial human encounter count is 0.")
        self.assertEqual(self.robot.performance.paths_selected, 0)
        print("Initial paths selected count is 0.")
        self.assertEqual(self.robot.performance.paths_avoided, 0)
        print("Initial path decision counts are 0.\n")
        
        nr, nc = 4, 5
        if self.sim.grid[nr][nc] == 3:
            self.robot.performance.record_human_encounter()
            
            paths = self.robot.perception.find_shortest_paths_to_nearest_object(
                self.sim, self.robot.r, self.robot.c, self.robot.MOVES
            )
            if paths:
                avoided_count = len(paths) - 1
                self.robot.performance.record_path_decision(avoided_count)
        
        self.assertEqual(self.robot.performance.humans_encountered, 1)
        print("Human encounter counter is 1.")
        self.assertEqual(self.robot.performance.paths_selected, 1)
        print("Paths selected counter is 1.")
        self.assertEqual(self.robot.performance.paths_avoided, 1)
        print("Paths avoided counter is 1.")
        print("Counters updated correctly.")


if __name__ == '__main__':
    unittest.main(verbosity=2)