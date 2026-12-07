import streamlit as st

#Initialize game values per brower session.
if "name" not in st.session_state:
    st.session_state.name = ""
if "health" not in st.session_state:
    st.session_state.health = 100
if "inventory" not in st.session_state:
    st.session_state.inventory = []
if "scene" not in st.session_state:
    st.session_state.scene = "start"
if "result" not in st.session_state:
    st.session_state.result = ""


st.title("Escape The Castle!")

#Show the game's title and the information the player carries.
if st.session_state.name:
    st.write(f"Player: {st.session_state.name}")
    st.write(f"Health: {st.session_state.health}")
    st.write(f"Inventory: {st.session_state.inventory}")

#Start screen: use a text input and button.
if st.session_state.scene =="start":
    st.subheader("Create your Character:")
    entered_name = st.text_input("What is your name?")
    if st.button("Start Adventure"):
        if entered_name.strip():
            st.session_state.name = entered_name.strip()
            st.session_state.scene = "cell"
            st.session_state.result = ""
            st.rerun()
        else:
            st.warning("Please enter your name first")

#Cell scene: convert the terminal choices into buttons.
elif st.session_state.scene == "cell":
    st.subheader("The Cell")
    st.write("You wake up in a dark castle cell.")
    st.write("You can see a door, a window and an old bed.")

    if st.button("Investigate the Door"):
        st.session_state.result = "The door is locked. You need a key"
    if st.button("Investigate the Window"):
        st.session_state.result = "The Window is too small to escape through"
    if st.button("Investigate the Bed"):
        if "Iron Key" not in st.session_state.inventory:
            st.session_state.inventory.append("Iron Key")
            st.session_state.result = "You have found a key."
            st.rerun()
        else:
            st.session_state.result = "There is nothing else under the bed"
 
    if st.session_state.result:
        st.info(st.session_state.result)
    if "Iron Key" in st.session_state.inventory:
        if st.button("Unlock the door and continue"):
              st.session_state.scene = "corridor"
              st.session_state.result = ""
              st.rerun()

#Corridor scene: use the SAME invertory as in cell.

elif st.session_state.scene == "corridor":
    st.subheader("The Corridor")
    st.write("You enter a long, dark corridor,")
    st.write("You notice an old wooden cabinet")
 
    if st.button("Open the cabinet"):
        if "Rusty Dagger" not in st.session_state.inventory:
            st.session_state.inventory.append("Rusty Dagger")
            st.session_state.result = "You found a Rusty Dagger!"
            st.rerun()
        else:
            st.session_state.result = "The Cabinet is Empty"
    if st.button("Leave the cabinet"):
        st.session_state.result = "You decide to leave the cabinet alone!"
 
    if st.session_state.result:
            st.info(st.session_state.result)


        

