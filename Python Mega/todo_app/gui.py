from modules import functions
import FreeSimpleGUI as fsg


label = fsg.Text("Enter a ToDo")
input_box = fsg.InputText(tooltip="Enter a ToDo", key="todo")
add_button = fsg.Button("Add")
list_box = fsg.Listbox(values=functions.get_todos(), key="todos", 
                       enable_events=True, size=[45, 10])
edit_button = fsg.Button("Edit")


#if you enclose each layout in a list it will add each layout item into its own line
window = fsg.Window("My ToDo App", 
                    layout=[[label], [input_box, add_button], [list_box, edit_button]], 
                    font=("Helvetica", 15))

while True:
    event, values = window.read()
    print(event, values, values["todos"])
    match event:
        case "Add"| "add":
            todos = functions.get_todos()
            new_todo = values["todo"] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            window["todos"].update(values=todos)

        case "Edit" | "edit":
            todo_to_edit = values["todos"][0]
            new_todo = values["todo"]

            todos = functions.get_todos()
            index = todos.index(todo_to_edit)
            todos[index] = new_todo
            functions.write_todos(todos)
            window["todos"].update(values=todos)

        case "todos":
            window["todo"].update(value=values["todos"][0])
            
        case fsg.WIN_CLOSED:
            break


window.close()