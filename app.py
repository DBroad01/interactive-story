import os
import streamlit as st
import random
from dotenv import load_dotenv
from google import genai

if load_dotenv is not None:
    load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key is not None else None

# ================================================================
# 1. PAGE SETUP — SAME APPROACH AS THE FINAL APP
# ================================================================

st.set_page_config(page_title="Escape the Castle", page_icon= "🏰", layout="centered")
st.title("🏰 Escape the Castle")

# ================================================================
# 2. GAME SETUP — INITIALISE VALUES ONCE
# ================================================================
 
if "game_started" not in st.session_state:
    st.session_state.game_started = False

def start_game(name):
    """Set the same starting values and seven-room route as the final app."""
    st.session_state.game_started = True
    st.session_state.player_name = name
    st.session_state.health = 5
    st.session_state.max_health = 5
    st.session_state.inventory = []
    st.session_state.rooms = ["cell", "corridor", "crypt", "library", "guard_room", "dungeon", "castle_gate"]
    st.session_state.room_number = 0
    st.session_state.result_type = ""
    st.session_state.result_message = ""
    st.session_state.result_value = ""
    st.session_state.action_complete = False

def restart_game():
    """Clear saved game values and return to the start screen."""
    st.session_state.clear()
    st.rerun()

def continue_game():
    """Clear the last action and move to the next room."""
    st.session_state.room_number +=1
    st.session_state.action_complete = False
    st.session_state.result_type = ""
    st.session_state.result_message = ""
    st.session_state.result_value = ""
    st.rerun()

def get_current_room():
    """Use the room number to find the name of the current room."""
    return st.session_state.rooms[st.session_state.room_number]

def generate_story(room, action, outcome, fallback):
    """Ask Gemini to narrate an event, as in the final app."""
    if client is None:
        return fallback, "No API key found. Showing the fallback description."

    inventory_text = ", ".join(st.session_state.inventory)

    prompt =f"""
You are the storyteller for a dark fantasy adventure game called Escape the Castle.

Player: {st.session_state.player_name}
Room: {room}
Health: {st.session_state.health} / {st.session_state.max_health}
Inventory: {inventory_text}
 
Action: {action}
Outcome: {outcome}
 
Describe what happens in 30-50 words.
 
Use second person.
Use atmospheric dark fantasy language.
Do not change the outcome.
Do not change health or inventory.
Do not introduce new choices.
""" 
    try:
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=prompt,
            generation_config={"thinking_level": "minimal"}
        )
        if interaction.output_text:
            return interaction.output_text
        return fallback
    except Exception as error:
        st.error(f"Gemini error: {error} ")
        return fallback



# ================================================================
# 3. REUSABLE DISPLAY FUNCTIONS — KEEP EVERY ROOM CONSISTENT
# ================================================================

def show_room(title, description):
    """Display a room heading and its description"""
    st.header(title)
    st.write(description)

def show_player_info():
    """Show the player information in the main page for todays lesson"""
    st.subheader(f"🧑 {st.session_state.player_name}")
    leftCol, rightCol = st.columns(2)
    with leftCol:
        st.write(f"❤️ Health: {st.session_state.health} / {st.session_state.max_health}")
    with rightCol:
        st.write(f"🎒 Inventory: {', '.join(st.session_state.inventory)}")
    st.caption(
        f"Room {st.session_state.room_number + 1}"
        f"of {len(st.session_state.rooms)}")
    st.divider()

def set_result(result_type, message, value=""):
    """Save the outcome so it remains visible after a rerun."""
    st.session_state.result_type = result_type
    st.session_state.result_message = message
    st.session_state.result_value = value
    st.session_state.action_complete = True
    st.rerun()

def show_result():
    """Show an appropriate message based on the saved result type."""
    kind = st.session_state.result_type
    message = st.session_state.result_message
    value = st.session_state.result_value
    if kind == "item":
        st.success(f"NEW ITEM: {value}" )
        st.write(message)
    elif kind == "damage":
        st.error(f"💔 DAMAGE: You lose {value} health.")
    elif kind == "heal":
        st.success(f"💚 HEALED: You recover {value} health.")
    elif kind == "success":
        st.success(message)
    else:
        st.info(message)

def show_continue_button(text ="Continue"):
    """Only offer Continue after the room action is finished."""  
    if st.button(text):
        continue_game()

def add_item(item):
    """Avoid duplicate items when a button is clicked again."""
    if item not in st.session_state.inventory:
        st.session_state.inventory.append(item)

def has_item(item):
    return item in st.session_state.inventory

def remove_item(item):
    if has_item(item):
        st.session_state.inventory.remove(item)

def take_damage(amount):
    st.session_state.health = max(0, st.session_state.health - amount)

def heal_player(amount):
    old_health = st.session_state.health
    st.session_state.health = min(st.session_state.max_health, st.session_state.health + amount)
    # RETURN how much the player actually recovered, not how much we offered.
    return st.session_state.health - old_health

# ================================================================
# GAME MECHANICS 
# ================================================================
def roll_dice(maxNumber):
    return random.randint(1, maxNumber)

def chance_encounter(button_text, room, action, success_number, success_outcome, success_fallback, failure_outcome, failure_fallback, damage, bonus_item = ""):
    if st.button(button_text):
        roll = roll_dice(6)
        # BONUS: the Rusty Dagger helps against the knight, like Rope at the river.
        if bonus_item != "" and has_item(bonus_item):
            roll += 2

        # Python (not AI) decides whether the player succeeds.
        if roll >= success_number:
            story = generate_story(room, action, success_outcome, success_fallback)
            set_result("success", story)
        else:
            take_damage(damage)
            story = generate_story(room, action, failure_outcome, failure_fallback)
            set_result("damage", story, damage)

        st.rerun()


# ================================================================
# 4. START SCREEN — NAME INPUT FROM DAY 1
# ================================================================# 

if not st.session_state.game_started:
    st.write("You wake beneath an ancient castle. Your goal is to escape. ")
    st.subheader("Create your Character:")
    entered_name = st.text_input("What is your name?")
    if st.button("Start Adventure"):
        if entered_name.strip():
            start_game(entered_name.strip())
            st.rerun()
        else:
            st.warning("Please enter your name first")

else:
    show_player_info()
    room = get_current_room()

#Game-over check: if health is zero, stop the game.
    if st.session_state.health <= 0:
        show_room("💀 Game Over", "Your strength gives out. The castle has claimed another victim.")
        st.error("You did not escape the castle")
        if st.button("🔄 Try Again"):
            restart_game()
        st.stop()
# ============================================================
# ROOM 1 — CELL
# ============================================================
#Cell scene: convert the terminal choices into buttons.

    if room == "cell":
        show_room("The Cell", "You wake up in a dark castle cell unsure of how you got here. You look around and see a metal bed, a window and the cell door. ")
        if not st.session_state.action_complete:
            left, middle, right = st.columns(3)
            with left:
                if st.button("Try the door"):
                    outcome = "The Player trys the door handle but it is locked!"
                    story = generate_story("The Cell", "You walk over to the door", outcome, "You turn to look for something else!")
                    st.warning(story)
            with middle:
                if st.button("Look at the window"):
                    outcome = "The player looks at the window but notices its too small to fit through"
                    story = generate_story("The Cell", "You walk over to the window", outcome, "It's too small to fit through")
                    st.warning(story)
            with right:
                if st.button("Check the metal bed"):
                    outcome = "The player checks the bed and finds a rusty key"
                    story = generate_story("The Cell", "You sit on the bed and notice something digging into you", outcome, "You found the key, you can now leave!")
                    add_item("Rusty Key")
                    set_result("success", story)
                    st.rerun()

        else:
            show_result()
            show_continue_button()


# ============================================================
# ROOM 2 — CORRIDOR
# ============================================================

#Corridor scene: use the SAME invertory as in cell.
    elif room == "corridor":
        show_room("The Corridor", "You enter a long, dark corridor. \n You notice an old wooden cabinet")
        if not st.session_state.action_complete:
            left, right = st.columns(2)
            with left:
                if st.button("Open the cabinet"):
                    roll = roll_dice(6)
                    if roll >= 3:
                        outcome = "The player searches the cabinet and finds a Rusty Dagger."
                        story = generate_story(
                            "The Corridor",
                            "search the old wooden cabinet",
                            outcome,
                            "Behind a stack of moldy cloth, you uncover a Rusty Dagger."
                        )
                        add_item("Rusty Dagger")
                        set_result("item", story, "Rusty Dagger")
                    else:
                        outcome = "The player searches the cabinet but finds no weapon."
                        story = generate_story(
                            "The Corridor",
                            "search the old wooden cabinet",
                            outcome,
                            "The cabinet creaks open, but it contains only dust and scraps."
                        )
                        set_result("success", story)
            with right:
                if st.button("Leave the cabinet"):
                    outcome = "The player doesnt pay the cabinet any attention"
                    story = generate_story("Corridor", "You leave the cell behind and walk into a dark dingy corridor, ahead you spot a old wooden cabinet", outcome, "You continue forward.")
                    set_result("success", story)
                    st.rerun()
        else:
            show_result()
            show_continue_button()

# ============================================================
# ROOM 3 — Crypt
# ============================================================
 
#⚰️ The Crypt", "A metal object glints beside a stone coffin."
#Give player the choice to investigate the stone
    elif room == "crypt":
        show_room("⚰️ The Crypt", "You stumble into a dimly lit room surrounded by dusty old coffins. A metal object glints beside a stone coffin, you hear noises coming from behind you!")
        if not st.session_state.action_complete:
            left, right = st.columns(2)
            with left:
                if st.button("Investigate"):
                    roll = roll_dice(6)
                    if roll >= 3:
                        add_item("Iron Key")
                        story = generate_story(
                            "The Crypt", "investigate the object beside a coffin",
                            "The player safely finds an Iron Key.",
                            "You carefully lift a heavy iron key from the stone floor."
                    )
                        set_result("item", story, "Iron Key")
                       
                    else:
                        take_damage(1)
                        story = generate_story(
                            "The Crypt",
                            "investigate the object beside a coffin",
                            "A skeletal hand attacks the player who loses 1 health",
                            "A skeletal hand bursts from the coffin and claws your arm!"
                            )
                        set_result("damage", story, 1)
                        st.rerun()
                    
        else:
            show_result()
            show_continue_button()
 
# ============================================================
# ROOM 4 — Library
# ============================================================
 
#📚 The Forgotten Library", "A strange green light shines from an old book."
    
    elif room == "library":
         #3-6: heal up to the maximum; 1-2: lose one health.
        show_room("📚 The Forgotten Library", "A strange green book glows on a shelf.")
        if not st.session_state.action_complete:
            left, right = st.columns(2)
            with left:
                if st.button("📖 Read the book"):
                    roll = roll_dice(6)
                    if roll >=3:
                        healed = heal_player(5)
                        if healed > 0:
                            story = generate_story(
                                "The Forgotten Library",
                                "read the glowing book",
                                "the book fully heals the player",
                                "Warm light flows from the pages and your injuries heal"
                                )
                            set_result("heal", story, healed)
                        else:
                             story = generate_story(
                                    "The Forgotten Library",
                                    "read the glowing book",
                                    "The player is at full health so nothing changes",
                                    "The book glows but your health is already full",
                                                            )
                             set_result("heal", story, healed)
                    else:
                        take_damage(1)
                        story = generate_story(  
                            "The Forgotten Library",
                            "read the glowing book",
                            "The cursed book causes the player to lose 1 health.",
                            "The writing twists across the page. Sharp pain hits you."
                        )
                        set_result("damage", story , 1)
                        st.rerun()
 
            with right:
                if st.button("🚪 Leave it alone"):
                    story = generate_story(
                        "The Forgotten Library",
                        "leave the book alone",
                        "The player leaves the book and continues safely",
                        "You decide not to touch the strange book"
                     )
                    set_result("story", story)
                    st.rerun()
        else:
            show_result()
            show_continue_button()    
            
            

# ================================================================
# THE GUARD ROOM - GENERATE ENCOUNTER TEXT WITH AI
# ================================================================

    elif room == "guard_room":
        show_room(
            "⚔️ The Guard Room",
            'A ghostly knight blocks the doorway. "No prisoner leaves this castle."',
        )
        if not st.session_state.action_complete:
            left, right = st.columns(2)
            with left:
                chance_encounter(
                    "⚔️ Fight the knight",  "The Guard Room", "Fight the knight", 4, "The player defeats the knight and can continnue", "You dodge the knights sword and strike back. The armour crashes down", "The player escapes the fight but loses 2 health", "The Knight strikes you before you can escape", 2, "Rusty Dagger")
            with right:
                chance_encounter("🏃 Run past", "The Guard Room", "run past the ghostly knight",
                    4,
                    "The player runs past the knight successfully.",
                    "You sprint past the knight and escape through the doorway.",
                    "The player escapes but loses 1 health while running.",
                    "You escape, but the knight's blade catches you as you run.",
                    1
                )

        else:
            show_result()
            show_continue_button()    

# ============================================================
#  DUNGEON
# ============================================================
    #⛓️ The Dungeon A bottle of red liquid lies among abandoned belongings.
 
    elif room == "dungeon":
            show_room("⛓️ The Dungeon",
                      "You enter the dungeon, you see a bottle of red liquid lying among some abandoned belongings.")
            
            if not st.session_state.action_complete:
                left, right = st.columns(2)
                with left:
                    if st.button("Inspect the bottle"):
                        roll = roll_dice(6)
                        if roll >= 3:
                            outcome = "The player finds a Health Potion among the abandoned belongings and adds it to their inventory."
                            add_item("Health Potion")
                            story = generate_story(
                                "The Dungeon",
                                "inspect the bottle among the abandoned belongings",
                                outcome,
                                "You lift the bottle from the dust and tuck the Health Potion away."
                            )
                            set_result("item", story, "Health Potion")
                        else:
                            outcome = "The player picks up the bottle, stumbles, and smashes the potion on the stone floor without getting hurt."
                            story = generate_story(
                                "The Dungeon",
                                "inspect the bottle among the abandoned belongings",
                                outcome,
                                "You stumble as you lift the bottle. It shatters across the stone floor, but you are unhurt."
                            )
                            set_result("story", story)
                with right:
                    if st.button("Leave"):
                        outcome = "The player leaves the bottle alone and leaves the room"
                        story = generate_story("The Dungeon", "You walk past the belongings", outcome, "Your hesitant about the bottle as your unsure what is inside")
                        set_result("success", story)
                        st.rerun()

               
            else:
                show_result()
                show_continue_button()
 
   
# ============================================================
# CASTLE GATE
# ============================================================
    #🌙 The Castle Gate
    #You reach the iron gate. Freedom is beyond it.
 
    elif room == "castle_gate":
        show_room("🌙 The Castle Gate", "You reach the huge iron gate. The forest lies beyond.")
        if has_item("Iron Key"):
            st.success("🔑 You have the Iron Key.")
            if not st.session_state.action_complete:
                if st.button("🔑 Unlock the gate"):
                    story = generate_story(
                        "The Castle Gate", "unlock the castle gate with the Iron Key",
                        "The key works. The player escapes the castle.",
                        "The iron gate swings open and you step into the forest."
                    )
                    set_result("success", story)
                    st.rerun()
            else:
                show_result()
                st.balloons()
                st.header("🏆 YOU ESCAPED THE CASTLE!")
        else:
            st.warning("🔒 The gate is locked. You must climb through an opening in the wall.")
            if not st.session_state.action_complete:
                chance_encounter(
                    "🧗 Climb through the opening", "The Castle Gate",
                    "climb through a dangerous opening in the ruined wall",
                    4,
                    "The player climbs through the wall and escapes the castle.",
                    "You squeeze through the ruined wall and land outside.",
                    "The player slips, loses 1 health, and does NOT escape.",
                    "You slip and crash painfully against the stone wall.",
                    1
                )
            else:
                show_result()
                if st.session_state.result_type == "success":
                    st.balloons()
                    st.header("🏆 YOU ESCAPED THE CASTLE!")
                elif st.session_state.health > 0:
                    if st.button("🧗 Try Again"):
                        # [NEW] Reset only the current action — stay at the gate.
                        st.session_state.action_complete = False
                        st.session_state.result_type = ""
                        st.session_state.result_message = ""
                        st.session_state.result_value = ""
                        st.rerun()
 
        st.divider()
        if st.button("🔄 Play Again"):
            restart_game()