import time

class Performance:
    def __init__(self):
        self.steps = 0
        self.collected = 0
        self.visited = set()
        self.start_time = time.time()
        
        self.humans_encountered = 0
        self.paths_selected = 0
        self.paths_avoided = 0

    def record_step(self, r, c):
        self.steps += 1
        self.visited.add((r, c))

    def record_collection(self):
        self.collected += 1
        
    def record_human_encounter(self):
        self.humans_encountered += 1
        
    def record_path_decision(self, avoided_count):
        self.paths_selected += 1
        self.paths_avoided += avoided_count

    def summary(self):
        time_taken = time.time() - self.start_time
        efficiency = self.collected / self.steps if self.steps else 0
        return {
            "Steps": self.steps,
            "Collected": self.collected,
            "Humans Encountered": self.humans_encountered,
            "Paths Selected": self.paths_selected,
            "Paths Avoided": self.paths_avoided,
            "Visited Cells": len(self.visited),
            "Efficiency": round(efficiency, 3),
            "Time (s)": round(time_taken, 2)
        }