from modules import functions
import FreeSimpleGUI as fsg


label = fsg.Text("Enter a ToDo")
input_box = fsg.InputText(tooltip="Enter a ToDo")
add_button = fsg.Button("Add")

#if you enclose each layout in a list it will add each layout item into its own line
window = fsg.Window("My ToDo App", layout=[[label, input_box, add_button]])
window.read()
window.close()