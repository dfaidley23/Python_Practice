import streamlit as st
from modules import functions

def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    functions.write_todos(todos)

todos = functions.get_todos()

st.title("My Todo App")
st.subheader("This is my todo app")
st.write("app text here")


for todo in todos:
    st.checkbox(todo)


st.text_input(label="Enter a todo", label_visibility="hidden", placeholder="Add a new ToDo...", 
              on_change=add_todo, key="new_todo")

# good to show what you are doing while developing
# st.session_state