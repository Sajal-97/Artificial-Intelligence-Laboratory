import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from environment.environment_setup import CampusSimulation
from action_perception.action import Actuator as Robot

def generate_report(robot):
    data = robot.performance.summary()

    with open("robot_report.txt", "w") as f:
        f.write("ROBOT SIMULATION REPORT (From Last Run)\n")
        f.write("=" * 40 + "\n\n")

        f.write("STRUCTURE:\n")
        f.write("- Environment\n- Perception\n- Action\n- Performance\n- Robot\n\n")

        f.write("ALGORITHM:\n")
        f.write("Random walk with obstacle avoidance & collection\n\n")

        f.write("TEST DATA:\n")
        f.write("Grid: 30x30\nBuildings: 2\n\n")

        f.write("PERFORMANCE:\n")
        for k, v in data.items():
            f.write(f"{k}: {v}\n")

        f.write("\nPATH LENGTH:\n")
        f.write(str(len(robot.path)))

def main():
    total_humans_encountered = 0
    total_paths_selected = 0
    total_paths_avoided = 0
    total_objects_collected = 0
    
    print("\n" + "="*50)

    for i in range(100):
        campus = CampusSimulation(size=30)
        
        campus.add_restricted_area((2,2), (10, 12))
        campus.add_restricted_area((27,21), (28, 29))

        campus.add_random_dirt(probability=0.2)
        campus.add_random_humans() 

        agent = Robot(campus)
        agent.run()
        
        stats = agent.performance.summary()
        humans = stats.get("Humans Encountered", 0)
        selected = stats.get("Paths Selected", 0)
        avoided = stats.get("Paths Avoided", 0)
        collected = stats.get("Collected", 0)

        print(f"RUN {i + 1} SUMMARY:")
        print(f"Number of human encountered: {humans}")
        print(f"Number of nearest path selected and avoided: {selected} selected, {avoided} avoided")
        print(f"Number of object collected: {collected}\n")
        
        total_humans_encountered += humans
        total_paths_selected += selected
        total_paths_avoided += avoided
        total_objects_collected += collected
        
        if i == 99:
            generate_report(agent)

    print("LAB 4 SIMULATION RESULTS (100 Runs)\n")
    print(f"Number of human encountered: {total_humans_encountered}")
    print(f"Number of nearest path selected and avoided: {total_paths_selected} selected, {total_paths_avoided} avoided")
    print(f"Number of object collected: {total_objects_collected}\n")
    print("Simulation Complete. Final run report saved to 'robot_report.txt'.")



def run_all_tests():
    
    project_root = Path(__file__).resolve().parent.parent
    test_dir = project_root / 'test'

    loader = unittest.TestLoader()
    
    try:
        suite = loader.discover(start_dir=str(test_dir), pattern='test*.py', top_level_dir=None)
    except ImportError as e:
        print(f"Error loading tests: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error finding tests: {e}")
        return False

    import io
    import contextlib

    runner = unittest.TextTestRunner(verbosity=2, buffer=False)

    capture = io.StringIO()

    with contextlib.redirect_stdout(capture), contextlib.redirect_stderr(capture):
        result = runner.run(suite)

    output = capture.getvalue()
    try:
        report_path = project_root / 'test' / 'test_report.txt'
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(output)
    except Exception as e:
        print(f"Could not write test report: {e}")

    print(output)

    if result.testsRun == 0:
        print("\nWARNING: 0 tests were run.")
        print("Check if test files exist there.")
        return False

    return result.wasSuccessful()

if __name__ == "__main__":
    tests_passed = run_all_tests()

    if tests_passed:
        print("\n" + "="*50)
        print("ALL TESTS PASSED.")
        print("="*50 + "\n")
        main()
    else:
        print("\n" + "="*50)
        print("TESTS FAILED.")
        print("Simulation aborted.")
        print("="*50 + "\n")