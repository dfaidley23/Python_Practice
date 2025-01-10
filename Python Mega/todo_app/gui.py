from modules import functions
import FreeSimpleGUI as fsg


label = fsg.Text("Enter a ToDo")
input_box = fsg.InputText(tooltip="Enter a ToDo", key="todo")
add_button = fsg.Button("Add")

#if you enclose each layout in a list it will add each layout item into its own line
window = fsg.Window("My ToDo App", 
                    layout=[[label, input_box, add_button]], 
                    font=("Helvetica", 20))

while True:
    event, values = window.read()
    print(event, values)
    match event:
        case "Add"| "add":
            todos = functions.get_todos()
            new_todo = values["todo"] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
        case fsg.WIN_CLOSED:
            break


window.close()