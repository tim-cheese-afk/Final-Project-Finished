#Import game files 
from room import *
from doors import *
from puzzle import *
from items import *

class Player:
    def __init__(self, name, location, inventory):
        self.name = name 
        self.location = location 
        self.inventory = inventory 
    def move_to(self, door):
        if self.location == door.room1: 
            self.location = door.room2 
        elif self.location == door.room2:
            self.location == door.room1 
    def add_item(self, item):
        self.inventory.append(item)
    def check_inventory(self):
        return self.inventory