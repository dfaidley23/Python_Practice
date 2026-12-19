from docx import Document
from html4docx import HtmlToDocx
import PySimpleGUI as sg
import win32com.client as win32
from datetime import datetime as dt
from pathlib import Path

Today = dt.now()

# function should be obvious with how I named it but this helps dynamically map bullet points enter into the GUI into the word .docx file based on how many items you enter.
def format_bullet_points(text_content):
    # Converts your input into an unordered list. If you wish for an ordered list change ul to ol and the bullet points change to numbers.
    # Not needed for this script but might help if you choose to make your own using pieces of the one i made here
    if not text_content.strip():
        return ""

    html = f""
    html += "<ul>"

    lines = text_content.split("\n")
    for line in lines:
        clean_line = line.strip()

        if clean_line.startswith("•"):
            clean_line = clean_line.lstrip("•").strip()

        if not clean_line:
            continue

        html += f"<li>{clean_line}</li>"

    html += "</ul>"
    return html

#PySimpleGUI section with built in bullet points explained further down
sg.theme("DarkBlack")
layout = [
    [sg.Push(), sg.Text("Please enter your Name: "), sg.InputText(size=(10, 2), key="-Name-"), sg.Push()],
    [sg.Push(), sg.Text("Accomplishments"), sg.Push()],
    [sg.Push(), sg.Multiline(size=(50, 7), default_text=("None"), enable_events=True, pad=10, key="-Accomplishments-"), sg.Push()],
    [sg.Push(), sg.Text("AI | Automation | Process Improvement Highlights"), sg.Push()],
    [sg.Push(), sg.Multiline(size=(50, 7), default_text=("None"), enable_events=True, pad=10, key="-AI_Automation_PIH-"), sg.Push()],
    [sg.Push(), sg.Text("Challenges"), sg.Push()],
    [sg.Push(), sg.Multiline(size=(50, 7), default_text=("None"), enable_events=True, pad=10, key="-Challenges-"), sg.Push()],
    [sg.Push(), sg.Text("Priorities"), sg.Push()],
    [sg.Push(), sg.Multiline(size=(50, 7), default_text=("None"), enable_events=True, pad=10, key="-Priorities-"), sg.Push()],
    [sg.Push(), sg.Button("Save Doc"), sg.Push(), sg.Button("Destroy Doc Attempt"), sg.Push()],
]

window = sg.Window("WAN Editor", layout, finalize=True)

# adding a comment to help anyone learn but this line binds the enter key to the window box for each section so it can then map bullet points to each new line when that key is pressed
window['-Accomplishments-'].bind('<Return>', 'ENTER_PRESSED')
window['-AI_Automation_PIH-'].bind('<Return>', 'ENTER_PRESSED')
window['-Challenges-'].bind('<Return>', 'ENTER_PRESSED')
window['-Priorities-'].bind('<Return>', 'ENTER_PRESSED')

while True:
    event, values = window.read()
    if event in (sg.WIN_CLOSED, "Destroy Doc Attempt"):
        break

    if event == '-Accomplishments-ENTER_PRESSED':
        current_text = values['-Accomplishments-'].strip()
        new_text = current_text + "\n"
        window['-Accomplishments-'].update(new_text)
    elif event == '-AI_Automation_PIH-ENTER_PRESSED':
        current_text = values['-AI_Automation_PIH-'].strip()
        new_text = current_text + "\n"
        window['-AI_Automation_PIH-'].update(new_text)
    elif event == '-Challenges-ENTER_PRESSED':
        current_text = values['-Challenges-'].strip()
        new_text = current_text + "\n"
        window['-Challenges-'].update(new_text)
    elif event == '-Priorities-ENTER_PRESSED':
        current_text = values['-Priorities-'].strip()
        new_text = current_text + "\n"
        window['-Priorities-'].update(new_text)

    if event == "Save Doc":
        #PSE WAN Word Doc formated to match the expected style of Vantor with built in bullet points and proper formatting for the .docx
        doc = Document()
        style_bullet = doc.styles["List Bullet"]
        style_bullet.font.name = "Aptos"
        parser = HtmlToDocx()
        html_Accomplishments = format_bullet_points(values["-Accomplishments-"])
        html_AI_Automation_PIH = format_bullet_points(values["-AI_Automation_PIH-"])
        html_Challenges = format_bullet_points(values["-Challenges-"])
        html_Priorities = format_bullet_points(values["-Priorities-"])
        html_string =  f"""\
            <HTML>
            <body>
            <p style="margin-left: 50%; font-size: 15px; font-family: aptos">{values["-Name-"].capitalize()} | Support Engineering | {Today:%m-%d-%Y}</p>
            <br><br>
                <p style="background-color: #600080; font-size: 15px; font-family: aptos"><strong>Accomplishments:</strong></p>
                {html_Accomplishments}
                <br>
                <p style="background-color: #600080; font-size: 15px; font-family: aptos"><strong>AI | Automation | Process Improvement Highlights:</strong></p>
                {html_AI_Automation_PIH}
                <br>
                <p style="background-color: #600080; font-size: 15px; font-family: aptos"><strong>Challenges:</strong></p>
                {html_Challenges}
                <br>
                <p style="background-color: #600080; font-size: 15px; font-family: aptos"><strong>Priorities:</strong></p>
                {html_Priorities}
                <br>
            </body>
            </HTML>
            """
        parser.add_html_to_document(html_string, doc)

        file_name = f"WAN_{Today:%m-%d-%Y}.docx"
        network_directory = Path(r"C:/Users/da026799/Documents/WANs")
        file_path = network_directory / f"{file_name}"


        doc.save(file_path)
        
        # Launch Outlook, grab the docx file, attach to the email formatted in this section
        # I left the error catcher here after I finished as this part broke more than anything else (while building this) so it has earned its place
        try:
            outlook = win32.Dispatch("outlook.application")
            mail = outlook.CreateItem(0) # 0 represents a mail item
            mail.To = ""
            mail.Subject = f"Engineering WAN {Today:%m-%d-%Y}"
            mail.HTMLBody = """\
            <HTML>
            <head>
            Hello,
            </head>
            <br><br>
            <body>
            <p>Please see the attached WAN for the previous week.</p>
            </body>
            <br><br>
            <footer>
            Regards,<br>
            David Faidley<br>
            <a href="mailto:"></a> <br>
            </footer>
            </HTML>
            """
            # for reference to the above comment this line below broke. It did not like the directory format being fed into it. 
            # Each time I went a new way of implementing the routes (either local or network based) it wanted a different format here. 
            # Like local(feeding a variable into the path directly) it wanted an rf"" but directory path as a variable (with the filename variable passed in before this section) it only requires a string format applied to it. 
            # these comments were made just to give insight to the team.
            mail.Attachments.Add(str(file_path))
            
            # you may choose to make this .Send() if we do the Monday edit but that removes your option to doublecheck the output file first
            mail.Display()

        except Exception as e:
            print(f"An error occurred: {e}")
        break

window.close()