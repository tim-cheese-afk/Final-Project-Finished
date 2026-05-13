#Import game files 
from player import *
from room import *
from doors import *
from puzzle import *
from items import *

#Main class 
class Main:
    def __init__(self, is_finished, player, rooms, introduction):
        self.is_finished = is_finished
        self.player = player 
        self.rooms = rooms
        self.introduction = introduction
    def start_game(self): 
        return self.introduction
    def quit_game(self, player, is_finished):
        if is_finished: 
            end_game(player)
    def add_rooms(self, door,roomOne, roomTwo):
        door.room1 = roomOne
        door.room2 = roomTwo

#Ends the game
def end_game(player):
    print(f"Congratulations, {player.name}! You have successfully completed the game! Just remember, that you get to choose what happens next.... - The Glitch \n")
    print("Game made by Tim B ")
    input()

#Connect every room with doors 
def add_rooms_main(game):
    game.add_rooms(desktopNorth, desktop, terminal)
    game.add_rooms(desktopWest, desktop, edge)
    game.add_rooms(desktopEast, desktop, minecraft)
    game.add_rooms(desktopSouth, desktop, windows11)

    game.add_rooms(edgeWest, edge, chrome)
    game.add_rooms(edgeEast, edge, desktop)
    game.add_rooms(chromeNorth, chrome, freeram)
    game.add_rooms(chromeEast, chrome, edge)
    game.add_rooms(freeramSouth, freeram, chrome)

    game.add_rooms(minecraftWest, minecraft, desktop)
    game.add_rooms(minecraftEast, minecraft, gd)
    game.add_rooms(gdWest, gd, minecraft)

    game.add_rooms(windows11North, windows11, desktop)
    game.add_rooms(windows11South, windows11, settings)
    game.add_rooms(settingsNorth, settings, windows11)

#Playtest and add collectable items to each room 
#Move 'item' variable from rooms to individual doors 

#Add ending 

#Main game loop 
def main(game, player):
    add_rooms_main(game)
    game.start_game()
    print(game.introduction)
    currentDoor = 0
    #While the game is not finished 
    while not game.is_finished:
        print(f"\nYou are in {player.location.name}. ")
        print(player.location.description)
        player_input = input("Which side of the room would you like to check? \n")
        #If player checks the North side, check if it is a door and if it is locked or not 
        if player_input.lower().strip() == "north":
            currentDoor = 0
        elif player_input.lower().strip() == "west":
            currentDoor = 1
        elif player_input.lower().strip() == "east":
            currentDoor = 2
        elif player_input.lower().strip() == "south":
            currentDoor = 3
        #Check for final player input 
        elif player_input.lower().strip() == "0817":
            if player.location.index == 8:
                game.quit_game(player, True)
            else:
                print("Bro really thought he was slick T_T. Nice cheats. ")
                continue
        #Check inventory 
        elif player_input.lower().strip() == "inventory":
            print(f"\033[33m{player.check_inventory()}\033[0m")
            continue
        #Quit game 
        elif player_input.lower().strip() == "quit":
            end_game()
        #Failsafe 
        else:
            print("Invalid input. Please enter 'north', 'west', 'east', 'south', 'inventory', or 'quit' ")
            continue
        
        #If the door is a locked door, print the description and attempt the solution
        if player.location.door[currentDoor].is_door:
            if player.location.door[currentDoor].is_locked:
                print(player.location.door[currentDoor].description)
                #Determines whether the door puzzle is based on input or inventory
                if isinstance(player.location.door[currentDoor].puzzle, ItemPuzzle):
                    #Print puzzle description and attempt puzzle 
                    puzzleDescription = player.location.door[currentDoor].puzzle.description
                    print(puzzleDescription)
                    puzzleAttempt = player.location.door[currentDoor].puzzle.attempt_solution(player.inventory)
                    #If puzzle is passed, move to next room 
                    if puzzleAttempt == True:
                        print("You have collected the required items and the door unlocks. You pass through the door. ")
                        player.location.door[currentDoor].unlock_door()
                        player.move_to(player.location.door[currentDoor])
                        continue
                    #If puzzle is failed, stay in current room
                    elif puzzleAttempt == False: 
                        print("You do not have the required items. Collect these items and try again. ")
                        continue
                else: 
                    #While the door is locked, keep attempting puzzle 
                    while player.location.door[currentDoor].is_locked:
                        #Print puzzle description and ask for player input 
                        exitPuzzle = False
                        puzzleDescription = player.location.door[currentDoor].puzzle.description
                        playerAttempt = input(puzzleDescription).lower().strip()
                        #Attempt puzzle with player input 
                        puzzleAttempt = player.location.door[currentDoor].puzzle.attempt_solution(playerAttempt)
                        #If the puzzle is passed, move to the next room 
                        if puzzleAttempt == True:
                            print("Success ")
                            print("You enter the next room. ")
                            player.location.door[currentDoor].unlock_door()
                            continue
                        #If the puzzle is failed, retry the puzzle 
                        elif puzzleAttempt == False: 
                            print("That is incorrect. Try again. ")
                            continue
                        #If the player decides to quit, remain in current room
                        elif puzzleAttempt == "exit":
                            print("You exit the puzzle. ")
                            exitPuzzle = True
                            break
                        #If player enters an invalid input, try again 
                        elif puzzleAttempt == "invalid":
                            print("Invalid input. Please try again. ")
                            continue
                        #If player does not enter an integer when required, try again 
                        elif puzzleAttempt == "integer":
                            print("Please enter an integer. ")
                            continue
                    if exitPuzzle:
                        continue
                    player.move_to(player.location.door[currentDoor])
                    continue
            #If the door is not locked, go to the next room 
            elif not player.location.door[currentDoor].is_locked:
                print(player.location.door[currentDoor].description)
                print("You enter the next room. ")
                player.move_to(player.location.door[currentDoor])
                continue
        else: 
            #If the door is a wall, print the description 
            print(player.location.door[currentDoor].description)
            #If the wall has an item, pick it up 
            if player.location.door[currentDoor].item:
                player.inventory.append(player.location.door[currentDoor].item.name)
                print(f"\033[33mYou have picked up {player.location.door[currentDoor].item.name} <------------------- \033[0m")
                print(player.location.door[currentDoor].item.description)
                player.location.door[currentDoor].item = None
            continue
            

#Item initialization
ram = Item("RAM", "The strange black bar has holes on the bottom and seems to vibrate. ", True)
gpu = Item("GPU", "The large, heavy black rectangle has a small slot at the bottom. ", True)
windowsActivationKey = Item("Windows Activation Key", "The small chip has the numbers \033[33m'0817'\033[0m on it - You might want to remember that. ", True)
troubleshooter = Item("Hotfix", "The futuristic AK-47 styled item has a small trigger and blue highlights ", False)

#Puzzle initialization 
puzzleDesktopTerminal = ItemPuzzle("The door requires the 3 digi-cores to open. ", None, ["RAM", "GPU", "Windows Activation Key"])
puzzleDesktopEdge = MathPuzzle("What is the sine of π radians? ", 0, None)
puzzleDesktopMinecraft = BooleanPuzzle("True or false: The Nether has water. ", "false", None)
puzzleDesktopWindows11 = StringPuzzle("What is the name of your current room? ", "desktop", None)

puzzleEdgeChrome = BooleanPuzzle("True or False: Lisa loves to smile. ", "false", None)
puzzleChromeFreeram = StringPuzzle("How many megabytes are in a gigabyte? ", "1000", None)
puzzleMinecraftGD = StringPuzzle("Who is Geometry Dash's developer? ", "robtop", None)
puzzleWindows11Settings = MathPuzzle("If you multiply all the digits on a phone dial pad, what number are you left with? ", 0, None)

#Door initialization 
desktopNorth = Door(True, "An ominous black door looms in front of you. ", True, puzzleDesktopTerminal, None, None, None)
desktopWest = Door(True, "A small metal door with a wide monitor and digital keyboard stands in front of you. ", True, puzzleDesktopEdge, None, None, None)
desktopEast = Door(True, "A blue portal stands in glows in front of you. ", True, puzzleDesktopMinecraft, None, None, None)
desktopSouth = Door(True, "A vault door is implanted into the wall. ", True, puzzleDesktopWindows11, None, None, None)

edgeNorth = Door(False, "A picture of the Mona Lisa is displayed on the wall, only dirtier. ", False, None, None, None, None)
edgeWest = Door(True, "A small button is implanted into a larger red door. ", True, puzzleEdgeChrome, None, None, None)
edgeEast = Door(True, "A small metal door stands in front of you. ", False, None, None, None, None)
edgeSouth = Door(False, "You spot a trash can knocked down on the ground. You pick it up. ", False, None, None, None, None)

chromeNorth = Door(True, "A strange crooked door stands in front of you. ", True, puzzleChromeFreeram, None, None, None)
chromeWest = Door(False, "'NEED. MORE. RAM. NEED. MORE. RAM. NEED. MORE. RAM. NEED. MORE. RAM. '", False, None, None, None, None)
chromeEast = Door(True, "A small button is implanted into a larger green door. ", False, None, None, None, None)
chromeSouth = Door(False, "A video of a running grey dinosaur is shown on a screen. ", False, None, None, None, None)

freeramNorth = Door(False, "This is a blank wall with a small shelf labeled 'Free RAM' on it. The shelf holds an object. ", False, None, None, None, ram)
freeramWest = Door(False, "This is a blank wall. ", False, None, None, None, None)
freeramEast = Door(False, "This is a blanker wall. ", False, None, None, None, None)
freeramSouth = Door(True, "The door is simple with one silver doorknob. ", False, None, None, None, None)

minecraftNorth = Door(False, "A dark cave looms from the ground. ", False, None, None, None, None)
minecraftWest = Door(True, "A blue portal is hidden in the trees. ", False, None, None, None, None)
minecraftEast = Door(True, "A yellow button stands before you. ", True, puzzleMinecraftGD, None, None, None)
minecraftSouth = Door(False, "A sheep stares at you. 'Merp' ", False, None, None, None, None)

gdNorth = Door(False, "A small sign says: 'ALTAIR 100%!' ", False, None, None, None, None)
gdWest = Door(True, "A green button shows itself on the wall before you. ", False, None, None, None, None)
gdEast = Door(False, "A small chest is placed on the glowing ground. It is labeled, 'Graphics.' Inside is an object. ", False, None, None, None, gpu)
gdSouth = Door(False, "Don't die at 96%. ", False, None, None, None, None)

windows11North = Door(True, "An open vault door is implanted into the wall. ", False, None, None, None, None)
windows11West = Door(False, "You see a cool-looking button that says 'start download' on it. \nYou press it and get flashbanged. Your vision turns blue and you start hallucinating frowny faces and error messages. ", False, None, None, None, None)
windows11East = Door(False, "A small desk with a note on it stands in the corner. The note says '0 is a special number.' ", False, None, None, None, None)
windows11South = Door(True, "You see a wooden office door with what looks like a number pad next to it. ", True, puzzleWindows11Settings, None, None, None)

settingsNorth = Door(True, "You see a wooden office door. ", False, None, None, None, None)
settingsWest = Door(False, "You spot a suspicious button that says: 'Free Keys.' You press it and see an object appear. ", False, None, None, None, windowsActivationKey)
settingsEast = Door(False, "A small nameplate is displayed on the wall. ", False, None, None, None, None)
settingsSouth = Door(False, "A large control panel with many buttons and switches streches across the entire South side. ", False, None, None, None, None)

#Room initialization 
desktop = Room(0, "Desktop", "The blue room has many different symbols displayed into the floor. There are 4 doors, one on each side of the room. The North door seems to glow with a menacing white. ", [desktopNorth, desktopWest, desktopEast, desktopSouth])
terminal = Room(8, "Terminal", "The dark room has no windows. The door behind you seems to fade away and you are left with a glowing screen and keyboard in the center of the room. \nYou walk up to the screen. 'Type the key to exit the simulation.'", [])
windows11 = Room(1, "Windows 11", "The dark blue room seems to have strange circuit-styled patters carved on the walls. ", [windows11North, windows11West, windows11East, windows11South])
settings = Room(2, "Settings", "The silver, metallic walls of the shiny room reflect the glow of flourescent lights. A control panel is displayed at the south end of the room. ", [settingsNorth, settingsWest, settingsEast, settingsSouth])
edge = Room(3, "Microsoft Edge", "The dingy room smells horrible. It looks like people dump their trash here. ", [edgeNorth, edgeWest, edgeEast, edgeSouth])
chrome = Room(4, "Google Chrome", "The room is beautifully decorated, with chandeliers and velvet red carpet adorning the room. There is a small keyboard in the center of the room. ", [chromeNorth, chromeWest, chromeEast, chromeSouth])
freeram = Room(5, "Free Ram", "Something feels off about this professional, office-style structure. ", [freeramNorth, freeramWest, freeramEast, freeramSouth])
minecraft = Room(6, "Minecraft", "The... 'place' is a sunny forest made of blocks. Cows and sheep roam around eating grass. ", [minecraftNorth, minecraftWest, minecraftEast, minecraftSouth])
gd = Room(7, "Geometry Dash", "The room is vast, with black spikes and floating yellow orbs everywhere you look. ", [gdNorth, gdWest, gdEast, gdSouth])

#Player initialization 
player1 = Player(input("Please enter your name. "), desktop, [])

#Game initialization 
introduction = "You wake up in a strange new place you feel is familiar. You try to remember what happened, but your memory is foggy. As you look around the large, bright blue room, you notice a message shown on the floor. 'Welcome to the simulation and thank you for participating. Collect 3 digi-cores to access the terminal and exit the experiment. Good luck and don't break anything. ' \n(At any point during the game, type 'inventory' to check your inventory, 'exit' to exit your current puzzle, or 'quit' to quit the game. )"
game1 = Main(False, player1, [], introduction)

main(game1, player1)