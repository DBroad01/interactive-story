# ==========================================
# ESCAPE THE CASTLE - COMPLETE GAME
# ==========================================
 
import random
 
# SHARED GAME INFORMATION
inventory = []
 
 
# ==========================================
# INTRODUCTION - COPY DAY 2 CODE
# ==========================================
 
def introduction():

    # TODO:
    # Copy your character creation code here.
    # Include:
    # - Welcome message
    # - Player name
    # - Character class
    # - Starting health and gold
    # - Remember to indent your code!
    
    print("=== ESCAPE THE CASTLE ==== ")
    print("Welcome, Adventurer! ")
    
    player_name = input("Please tell me your name?! ")
    character_class = input("What is your class?! ")
    age = int(input("What is your age?! "))

    player_health = 100
    player_gold = 30
    has_key = False
    inventory = []

    print(f"=== YOUR CHARACTER === ")
    print(f"Name: {player_name} ")
    print(f"Class: {character_class} ")
    print(f"Age: {age} ")
    print(f"Health: {player_health} ")
    print(f"Gold: {player_gold} ")
    print(f"Has Key: {has_key} ")

    print(f"\nWelcome {player_name}, you find yourself waking up in a dark and damp cell of a mysterious castle. ")
    print("You must find a way to escape!. ")
    print("Good Luck Adventurer! ")

introduction()


# ==========================================
# CELL - COPY DAY 3/4 CODE
# ==========================================

def cell():

    # TODO:
    # Copy your Cell scene here.
    # Include:
    # - Door, window and bed choices
    # - While loop
    # - Finding the Iron Key
    # - Adding the key to inventory
    # - Remove any separate inventory = []
    #   from your original scene.

    print("You wake up in a dark castle cell.")
    print("You can see a door, a window and an old bed.")
    has_key = False
    while has_key == False:
        # Ask the player what they want to investigate
        # .lower() converts their answer to lowercase
        choice = input("Investigate the door, window or bed? ").lower()

        if choice == "door":
            print("You walk towards the door.")
            print("You try the handle, but it is locked.")
        
        elif  choice == "window":
            print("You look through the window.")
            print("It is too small to escape through")
        
        elif choice == "bed":
            print("You look underneath the bed.")
            print("You find a small Iron Key")
            inventory.append("Iron Key")
            has_key = True
        else:
            print("You decide not to investigate anything")


cell()



# ==========================================
# CORRIDOR - COPY DAY 3/4 CODE
# ==========================================

def corridor():

    # TODO:
    # Copy your Corridor scene here.
    #Include:
    # - Cabinet choice
    # - Finding the Rusty Dagger
    # - Adding the dagger to inventory
    # - creature_list = ["Guard","Ghost", "Rat"]

    #EXTENSION
    # Then add:
    # - List of possible creatures
    # - random.choice()
    # - Call encounter() with the chosen creature

    # def encounter(creature):
    
        # TODO:

        # Include:
        # - Guard
        # - Ghost
        # - Rat
        # - Different messages for each creature

    print("You enter a long, dark corridor.")
    print("You notice an old wooden cabinet.")

    choice = input("Do you open the cabinet? yes/no: ").lower()

    if choice == "yes":
        print("You open the cabinet")
        print("Inside, you find a Rusty Dagger!")
        inventory.append("Rusty Dagger")
        print("You Pick up the dagger")
    
    else:
        print("You leave the cabinet alone")

        print(f"\nYour inventory: {inventory}")
    
    if "Rusty Dagger" in inventory:
        print("You have a weapon to defend yourself")
    else:
        print("You don't have a weapon yet")

    def encounter(creature):
        if creature == "Ghost":
            print("You hear a noise in the distance so you turn")
            print("You see a Ghost floating towards you!")
        elif creature == "Guard":
            print("You hear someone yell for you to stop right there, you turn around")
            print("You see a guard standing in the distance staring at you!")
        else:
            print("You hear a noise that sounds like something scatching on leather!")
            print("You look down to see a rat nibbling on your boots!")

    creature_list = ["Ghost", "Guard", "Rat",]
    creature = random.choice(creature_list)

    encounter(creature)

corridor()
# ==========================================
# LIBRARY - NEW SCENE
# ==========================================

# def library():

#     # TODO:
#     # Create a Library scene.
#     #
#     # The player discovers a clue to the
#     # password needed to escape the castle.
#     #
#     # Use:
#     # - print()
#     # - input()
#     # - if/elif/else
#     # - A while loop

def library():

    print("You run out of the corridor and into a room")
    print("You see bookcases as far as the eyes can see, there must be thousands of books!.")
    
    print("As you walk along you notice: A tattered book, A Slightly burnt bit of parchment and a letter! laying on a table! ")
    has_password = False
    while has_password == False:
        choice = input("Do you choose to look at the book, parchment or letter: ").lower()
        
        if choice == "book":
            print("You realise its a book about the history of the castle you are in!")
        
        elif choice == "letter":
            print("you open the letter but nothing is inside!")
        
        elif choice == "parchment":
            print("You see some small scribbled writting, it mentions the word dragon, you save this for later!")
            print("You leave the library and find yoursle at the castle gate")
            inventory.append("Parchment mentioning dragon")
            has_password = True
        else:
            print("You choose not to investergate!")

    
library()
# ==========================================
# CASTLE GATE - NEW SCENE
# ==========================================

# def castle_gate():

#     # TODO:
#     # Create the final escape challenge.
#     #
#     # The player must enter the correct
#     # password to unlock the gate.
#     #
#     # Use a while loop to allow retries.
#     #
#     # Display a victory message when
#     # the player escapes.

def castle_gate():

    print("You step out into the castle grounds where you stumble on a guard at the exit, he is demanding a password to open the gate. ")
    password = ""
    while password != "dragon":
        password = input("You respond with? (dragon, castle, help): ").lower()
    
        if password == "dragon":
            print("The guard nods and the gate rises up")
            print("CONGRATULATIIONS the guard steps away and lets you through!")
            print("You Have Escaped from the castle!")
            print("Well done, brave adventure!!")
        elif password == "castle":
            print("The guard says your close but it is incorrect, try again.")
        elif password == "help":
            print("The gaurd leans in and whispers it breaths fire.")
        else:
            print("The gaurd stands firm refusing you to let you through")

castle_gate()

# ==========================================
# MAIN GAME
# ==========================================

def play_game():

    introduction()
    cell()
    corridor()
    library()
    castle_gate()


# Start the game
play_game()
