import os
import streamlit as st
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
    if kind == "item":
        st.success(f"NEW ITEM: {st.session_state.result_value}" )
        st.write(message)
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

# ============================================================
# ROOM 1 — CELL (MODEL SIMPLE CONTINUE NAVIGATION)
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
                    st.success(story)
            with middle:
                if st.button("Look at the window"):
                    outcome = "The player looks at the window but notices its too small to fit through"
                    story = generate_story("The Cell", "You walk over to the window", outcome, "It's too small to fit through")
                    st.success(story)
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
                    outcome = "The player opens the cabinet, in the corner of the cabinet they spot a rusty sword"
                    story = generate_story("Corridor", "You leave the cell behind and walk into a dark dingy corridor, ahead you spot a old wooden cabinet", outcome, "You take the sword and continue.")
                    add_item("Rusty Dagger")
                    set_result("success", story)
                    st.rerun()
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
                if st.button("Investigate the metal object"):
                    outcome = "The player finds and takes a Rusty Shield. A skeleton attacks;" "the player blocks its strike with the shield, defeats it, and escapes " "the crypt toward the library."
                    story = generate_story("The Crypt", "You investigate the glinting metal object", outcome, "You take the rusty shield. A skeleton lunges at you and you block its strike defeat it and hurry toward the library.")
                    add_item("Rusty Shield")
                    set_result("success", story)
                    st.rerun()
            with right:
                if st.button("Run away"):
                    outcome = "The player is spooked by the skeleton and trys to escape but unavoidably trips and hurts there knee on a stone path way but gets up and runs away"
                    story = generate_story("The Crypt", "You run away from the skeleton", outcome, "You hurt yourself, but don't have time to dwell on it as you but you get up and run away.",)
                    st.session_state.health -= 1
                    set_result("success", story)
                    st.rerun()
        else:
            show_result()
            show_continue_button()
 
# ============================================================
# ROOM 4 — Library
# ============================================================
 
#📚 The Forgotten Library", "A strange green light shines from an old book."
    
    elif room == "library":
        show_room(
            "📚 The Forgotten Library",
            "You managed to escape and shut the door behind you. You turn around and see a strange green light shining from an old book.")

        if not st.session_state.action_complete:
            left, middle, right = st.columns(3)

            with left:
                if st.button("Read the glowing book"):
                    outcome = ("The player carefully reads the book they see the word dragon illiuminating from inside")
                    story = generate_story(
                        "The Library", "You walk over to the glowing book", outcome, "The glowing pages reveal the word dragon. You tear out the page and put it in your pocket.",)
                    add_item("Password -'dragon'")
                    set_result("success", story)
                    st.rerun()
            with middle:
                if st.button("Touch the green light"):
                    outcome = "Player rushes to the book and accidently touches the green light resulting in a burn"
                    story = generate_story("The Library", "You run over to the book out of curiousity", outcome, "You scream in pain as you drop the book.")
                    st.session_state.health -= 1
                    set_result("success", story)
                    st.rerun()
            with right:
                if st.button("Leave the book alone"):
                    outcome = "The player leaves the book alone"
                    story = generate_story("The Library", "You find the book floating in the air", outcome, "You walk away out of suspicion and you leave the library." )
                    set_result("success", story)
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
                if st.button("⚔️ Fight the knight"):
                    # IMPORTANT: Python fixes the result BEFORE AI is called.
                    outcome = "The player defeats the knight and can  continue"
                    story = generate_story("The Guard Room", "fight the ghostly knight", outcome, "You dodge the knight's sword. The armour crashes to the floor")
                    set_result("success", story,)
                    st.rerun()
            with right:
                if st.button("🏃 Run past"):
                    outcome = "The player escapes past the knight without injury"
                    story = generate_story("The Guard Room", "run past the ghostly knight", outcome, "You sprint past the knight and escape through the doorway")
                    set_result("success", story)
                    st.rerun()    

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
                        outcome = "The player picks up the bottle with the red liquid from the abandoned belongings and finds it is a health potion"
                        story = generate_story("The Dungeon", "You walk over to the abandoned belongings", outcome, "You put the bottle in your inventory")
                        add_item("Health Potion")
                        set_result("success", story,)
                        st.rerun()
                with right:
                    if st.button("Leave"):
                        outcome = "The player leaves the bottle alone and leaves the room"
                        story = generate_story("The Dungeon", "You walk past the belongings", outcome, "Your hesitant about the bottle as your unsure what is inside")
                        set_result("success", story,)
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
            show_room("🌙 The Castle Gate", "You reach the iron gate. Freedom is beyond it." 
                       "A Guard stands firmly in front and tells you his a man of his word, if you can guess the password he will let you through!")
            if not st.session_state.action_complete:
                with st.form("castle_password_form"):
                    password_guess = st.text_input("What password do you give the guard?")
                    submitted = st.form_submit_button("Submit password")

                if submitted:
                    if password_guess.strip().lower() == "dragon":
                        outcome = "The player presents the guard with the password"
                        story = generate_story("The Castle Gate", "You give the guard your password", outcome, "The Guard steps aside.")
                        set_result("success", story)
                    else:
                        st.warning("The guard shakes his head. That is not the password. Try again.")

                left, right = st.columns(2)
                with left:
                    if st.button("Help"):
                        outcome = "The guard gives a cryptic clue about a fire-breathing creature, but does not reveal the password."
                        story = generate_story("The Castle Gate", "You ask the guard for help", outcome, "The guard leans in and whispers, 'It breathes fire.'")
                        st.success(story)
                with right:
                    if st.button("Do Nothing"):
                        outcome = "The player waits silently while the guard grows impatient."
                        story = generate_story("The Castle Gate", "You stand in front of the guard", outcome, "The guard taps his foot impatiently.",)
                        st.success(story)
            
            else:
                show_result()
                st.header("🏆 YOU ESCAPED THE CASTLE!")
                st.balloons()
       
            st.divider()
            if st.button("🔄 Play Again"):
                st.balloons()
                restart_game()