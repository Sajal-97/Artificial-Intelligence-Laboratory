import unittest
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from performance.performance import Performance

class TestPerformance(unittest.TestCase):
    def setUp(self):
        print(f"\nStart: {self._testMethodName}")
        self.perf = Performance()

    def tearDown(self):
        print(f"End:   {self._testMethodName} -> Passed")

    def test_efficiency(self):
        print("Calculating performance metrics")
        self.perf.steps = 10
        self.perf.collected = 5
        stats = self.perf.summary()
        self.assertEqual(stats["Efficiency"], 0.5)
        print("Verifying efficiency calculation\nExpected: 0.5\nActual: ", stats["Efficiency"], "\nPassed\n")
