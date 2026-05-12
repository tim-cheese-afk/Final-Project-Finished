#Import game files 
from player import *
from room import *
from puzzle import *
from items import *

class Door: 
    def __init__(self, is_door, description, is_locked, puzzle, room1, room2, item): 
        self.is_door = is_door 
        self.description = description 
        self.is_locked = is_locked
        self.puzzle = puzzle 
        self.room1 = room1 
        self.room2 = room2 
        self.item = item
    def check_door(self, door):
        if door.is_door:
            return door.description 
        else: 
            return door.description 
    def unlock_door(self):
        self.is_locked = False