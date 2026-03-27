import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from environment.environment_setup import CampusSimulation
from action_perception.action import Actuator
from action_perception.perception import Perception
from performance.performance import Performance

class TestCampusSimulation(unittest.TestCase):
    def setUp(self):
        print(f"\nStart: {self._testMethodName}")
        self.size = 10
        self.sim = CampusSimulation(size=self.size)

    def tearDown(self):
        print(f"End:   {self._testMethodName} -> Passed")

    def test_grid_initialization(self):
        print("Checking grid dimensions (10x10)")
        self.assertEqual(len(self.sim.grid), 10)
        print("Verifying gird len.\nExpected: 10\nActual: ", len(self.sim.grid), "\nPassed\n")
        self.assertEqual(len(self.sim.grid[0]), 10)
        print("Verifying grid row length.\nExpected: 10\nActual: ", len(self.sim.grid[0]), "\nPassed\n")
        self.assertEqual(self.sim.grid[0][0], 0)
        print("Verifying initial cell value.\nExpected: 0\nActual: ", self.sim.grid[0][0], "\nPassed\n")

    def test_is_valid(self):
        print("Checking valid vs invalid coordinates")
        self.assertTrue(self.sim.is_valid(0, 0))
        print("Verifying valid coordinates (0,0)\nExpected: True\nActual: ", self.sim.is_valid(0, 0), "\nPassed\n")
        self.assertFalse(self.sim.is_valid(-1, 0))
        print("Verifying invalid coordinates (-1,0)\nExpected: False\nActual: ", self.sim.is_valid(-1, 0), "\nPassed\n")
        self.assertFalse(self.sim.is_valid(10, 10))
        print("Verifying invalid coordinates (10,10)\nExpected: False\nActual: ", self.sim.is_valid(10, 10), "\nPassed\n")

    def test_is_boundary(self):
        print("Checking boundary logic")
        self.assertTrue(self.sim.is_boundary(0, 5))
        print("Verifying boundary coordinates (0,5)\nExpected: True\nActual: ", self.sim.is_boundary(0, 5), "\nPassed\n")
        self.assertFalse(self.sim.is_boundary(5, 5))
        print("Verifying non-boundary coordinates (5,5)\nExpected: False\nActual: ", self.sim.is_boundary(5, 5), "\nPassed\n")

    def test_add_restricted_area(self):
        print("Verifying restricted area creation")
        self.sim.add_restricted_area((1, 1), (2, 2))
        print("Verifying restricted area coordinates (1,1) to (2,2)\nExpected: 2\nActual: ", self.sim.grid[1][1], "\nPassed\n")
        self.assertEqual(self.sim.grid[1][1], 2)
        print("Verifying restricted area coordinates (1,1)\nExpected: 2\nActual: ", self.sim.grid[1][1], "\nPassed\n")

    def test_location_lists(self):
        print("Verifying list categorization")
        self.sim.grid[0][0] = 1 
        self.sim.grid[0][1] = 2 
        clean, dirt, restricted, accessible = self.sim.get_location_lists()
        self.assertIn((0,0), dirt)
        print("Verifying dirt cell (0,0)\nExpected: (0,0) in dirt list\nActual: ", (0,0) in dirt, "\nPassed\n")
        self.assertIn((0,1), restricted)
        print("Verifying restricted cell (0,1)\nExpected: (0,1) in restricted list\nActual: ", (0,1) in restricted, "\nPassed\n")