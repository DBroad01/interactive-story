# Welcome the player
print("=== ESCAPE THE CASTLE ==== ")
print("Welcome, Adventurer! ")

# Get information from the player
player_name = input("Please tell me your name?! ")
character_class = input("What is your class?! ")
age = int(input("What is your age?! "))

# Set starting values
player_health = 100
player_gold = 30
has_key = False
inventory = []

# Display the character profile
print(f"=== YOUR CHARACTER === ")
print(f"Name: {player_name} ")
print(f"Class: {character_class} ")
print(f"Age: {age} ")
print(f"Health: {player_health} ")
print(f"Gold: {player_gold} ")
print(f"Has Key: {has_key} ")

# Begin the story
print(f"\nDear {player_name}, you find yourself in a dark cell of a mysterious castle. ")
print("You must find a way to escape before the guards return. ")
print("Good Luck Adventurer! ")

# ==========================================
# ESCAPE THE CASTLE - SCENE 1: THE CELL
# ==========================================
 
# Introduce the scene to the player
def cell():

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
# ESCAPE THE CASTLE - SCENE 2: THE CORRIDOR
# ==========================================
 
# Introduce the scene
print("You enter a long, dark corridor.")
print("You notice an old wooden cabinet.")

choice = input("Do you open the cabinet? yes/no:").lower()
 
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


