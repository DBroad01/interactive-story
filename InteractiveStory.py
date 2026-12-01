print("=== ESCAPE THE CASTLE ==== ")
print("Welcome, Adventurer! ")

player_name = input("What is your name?! ")
character_class = input("What is your class?! ")
age = int(input("What is your age?! "))

player_health = 100
player_gold = 30
has_key = False

print(f"=== YOUR CHARACTER === ")
print(f"Name: {player_name} ")
print(f"Class: {character_class} ")
print(f"Age: {age} ")
print(f"Health: {player_health} ")
print(f"Gold: {player_gold} ")
print(f"Has Key: {has_key} ")

print(f"\nDear {player_name}, you find yourself in a dark cell of a mysterious castle. ")
print("You must find a way to escape before the guards return. ")
print("Good Luck Adventurer! ")