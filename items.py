#Import game files 
from player import *
from room import *
from doors import *
from puzzle import *

class Item:
    def __init__(self, name, description, required):
        self.name = name 
        self.description = description 
        self.required = required 
    def check_item(self):
        return self.description 