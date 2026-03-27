import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from environment.environment_setup import CampusSimulation
from action_perception.perception import Perception

class TestPerception(unittest.TestCase):
    def setUp(self):
        print(f"\nStart: {self._testMethodName}")
        self.sim = CampusSimulation(size=5)
        self.perception = Perception()

    def tearDown(self):
        print(f"End:   {self._testMethodName} -> Passed")

    def test_sense_surroundings(self):
        print("Sensing nearby objects")
        self.sim.grid[1][2] = 2
        surroundings = self.perception.sense(self.sim, 1, 1)
        self.assertEqual(surroundings["RIGHT"], 2)
        print("Verifying perception of restricted area to the right of (1,1)\nExpected: 2\nActual: ", surroundings["RIGHT"], "\nPassed\n")
