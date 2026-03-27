import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from environment.environment_setup import CampusSimulation
from action_perception.action import Actuator

class TestActuator(unittest.TestCase):
    def setUp(self):
        print(f"\nStart: {self._testMethodName}")
        self.sim = CampusSimulation(size=10)
        self.robot = Actuator(self.sim)

    def tearDown(self):
        print(f"End:   {self._testMethodName} -> Passed")

    def test_execute_calculation(self):
        print("Calculating next step coordinates")
        nr, nc = self.robot.execute("UP", 5, 5)
        self.assertEqual((nr, nc), (4, 5))
        print("Verifying UP action from (5,5)\nExpected: (4,5)\nActual: ", (nr, nc), "\nPassed\n")
        nr, nc = self.robot.execute("DOWN", 4, 4)
        self.assertEqual((nr, nc), (5, 4))
        print("Verifying DOWN action from (4,4)\nExpected: (5,4)\nActual: ", (nr, nc), "\nPassed\n")
        nr, nc = self.robot.execute("LEFT", 3, 3)
        self.assertEqual((nr, nc), (3, 2))
        print("Verifying LEFT action from (3,3)\nExpected: (3,2)\nActual: ", (nr, nc), "\nPassed\n")
        nr, nc = self.robot.execute("RIGHT", 2, 2)
        self.assertEqual((nr, nc), (2, 3))
        print("Verifying RIGHT action from (2,2)\nExpected: (2,3)\nActual: ", (nr, nc), "\nPassed\n")
        

    def test_collect(self):
        print("Testing dirt collection")
        self.sim.grid[5][5] = 1
        self.robot.r, self.robot.c = 5, 5
        self.robot.collect()
        self.assertEqual(self.sim.grid[5][5], 0)
        print("Verifying dirt collection at (5,5)\nExpected: 0\nActual: ", self.sim.grid[5][5], "\nPassed\n")
        self.assertEqual(self.robot.performance.collected, 1)
        print("Verifying performance update after collection\nExpected: 1 collected\nActual: ", self.robot.performance.collected, "\nPassed\n")
