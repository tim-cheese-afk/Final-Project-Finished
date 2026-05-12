#Import game files 
from player import *
from room import *
from doors import *
from items import *

class Puzzle: 
    def __init__(self, description, solution):
        self.description = description 
        self.solution = solution
    def attempt_solution(self):
        pass
    def exit_puzzle():
        pass

class MathPuzzle(Puzzle):
    def __init__(self, description, solution, item):
        Puzzle.__init__(self, description, solution)
        self.item = item
    def attempt_solution(self, solution):
        if solution.isdigit():
            solution = int(solution)
            if isinstance(solution, int):
                if solution == self.solution:
                    return True
                else:
                    return "invalid"
        elif solution.lower().strip() == "exit":
            return "exit"
        else:
            return "integer"

class BooleanPuzzle(Puzzle):
    def __init__(self, description, solution, item):
        Puzzle.__init__(self, description, solution)
        self.item = item
    def attempt_solution(self, solution):
        if solution.lower().strip() == self.solution:
            return True
        elif solution.lower().strip() == "exit":
            return "exit"
        else:
            return "invalid"

class StringPuzzle(Puzzle):
    def __init__(self, description, solution, item):
        Puzzle.__init__(self, description, solution)
        self.item = item
    def attempt_solution(self, solution):
        if solution.lower().strip() == self.solution:
            return True
        elif solution.lower().strip() == "exit":
            return "exit"
        else:
            return False

class ItemPuzzle(Puzzle):
    def __init__(self, description, solution, item):
        Puzzle.__init__(self, description, solution)
        self.item = item
    def attempt_solution(self, inventory):
        collectedItems = 0
        for i in inventory:
            if i.lower().strip() == self.item[0].lower().strip():
                collectedItems += 1
            elif i.lower().strip() == self.item[1].lower().strip():
                collectedItems += 1
            elif i.lower().strip() == self.item[2].lower().strip():
                collectedItems += 1
        if collectedItems == 3:
            return True
        else:
            return False