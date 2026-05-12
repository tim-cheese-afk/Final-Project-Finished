#Import game files 
from player import *
from doors import *
from puzzle import *
from items import *

class Room:
    def __init__(self, index, name, description, door):
        self.index = index 
        self.name = name 
        self.description = description 
        self.door = door 
    def enter(self, nextRoom):
        self.location = nextRoom
    def describe(room):
        return room.description