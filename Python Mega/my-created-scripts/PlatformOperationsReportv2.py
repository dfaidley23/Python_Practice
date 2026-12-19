import PySimpleGUI as sg
import win32com.client as win32
from datetime import datetime as dt, timedelta
from pathlib import Path


Today = dt.now()
Tomorrow = Today + timedelta(days=1)
Time = dt.now().time()

if Time.hour < 24:
    runDate = Tomorrow
else:
    runDate = Today

img_source = Path(r"C:/Users/Documents/Python/Work/img/POR_Banner.png")


sg.theme("DarkBlack")
layout = [
    [sg.Push(), sg.Text("Select Status:"), sg.Push()],
    [sg.Text("Platforms"), sg.Push(), sg.Text("Days"),sg.Push(), sg.Text("Swings"),sg.Push(), sg.Text("Mids"), sg.Push()],
    [sg.Text("Vantor Hub"), sg.Push(), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-DAYS1-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-SWINGS1-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-MIDS1-", pad=10)],
    [sg.Text("GEGD Pro"), sg.Push(), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-DAYS2-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-SWINGS2-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-MIDS2-", pad=10)],
    [sg.Text("GEGD Pro (SIPR)"), sg.Push(), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-DAYS3-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-SWINGS3-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-MIDS3-", pad=10)],
    [sg.Text("DAF74 - ghi7"), sg.Push(), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-DAYS4-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-SWINGS4-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-MIDS4-", pad=10)],
    [sg.Text("DAF75 - g2zp"), sg.Push(), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-DAYS5-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-SWINGS5-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-MIDS5-", pad=10)],
    [sg.Text("DAF81 - gg7m"), sg.Push(), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-DAYS6-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-SWINGS6-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-MIDS6-", pad=10)],
    [sg.Text("DAF82 - gi7u"), sg.Push(), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-DAYS7-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-SWINGS7-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-MIDS7-", pad=10)],
    [sg.Text("DAF84 - gbtz"), sg.Push(), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-DAYS8-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-SWINGS8-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-MIDS8-", pad=10)],
    [sg.Text("DAF85 - g0b6"), sg.Push(), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-DAYS9-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-SWINGS9-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-MIDS9-", pad=10)],
    [sg.Text("DAF88 - gxiq"), sg.Push(), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-DAYS10-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable"], default_value="Available", key="-SWINGS10-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-MIDS10-", pad=10)],
    [sg.Text("Ingest"), sg.Push(), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-DAYS11-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-SWINGS11-", pad=10), sg.Combo(["Available", "Degraded", "Unavailable", "Maintenance"], default_value="Available", key="-MIDS11-", pad=10)],
    [sg.Push(), sg.Button("Create Email"), sg.Push()]
]
window = sg.Window("P.O.R. Status Selector", layout)


while True:
    event, values = window.read()
    if event in (sg.WIN_CLOSED, "Exit"):
        break

    if event == "Create Email":
        obj = win32.Dispatch("Outlook.Application")
        olMailItem = 0x0
        const=win32.constants
        newMail = obj.CreateItem(olMailItem)
        newMail.HTMLBody = f"""
            <HTML>
                <head>
                <img src="{img_source}", width="100%">
                <br><br><br><br>
                Hello,
                <br><br>
                Here is today's Operations Report.
                <style>
                    table {{
                    font-family: arial, sans-serif;
                    font-size: 14;
                    border-collapse: collapse;
                    width: 100%;
                    }}
                    th {{
                    border: 1px solid #000000;
                    text-align: center;
                    background-color: #BEBEBE;
                    }}
                    td {{
                    border: 1px solid #000000;
                    text-align: center;
                    }}
                    #notes {{
                    width: 50%;
                    }}
                    #bg-color {{
                    background-color: #FFFFFF;
                    }}
                    #g {{
                    background-color: #00FF00;
                    }}
                    #Available {{
                    background-color: #00FF00;
                    }}
                    #Degraded {{
                    background-color: #FFFF00;
                    }}
                    #Unavailable {{
                    background-color: #FF0000;
                    }}
                    #Maintenance {{
                    background-color: #0000FF;
                    }}
                </style>
                </head>
                <br><br><br><br>
                <body>
                <table id="bg-color">
                    <tr>
                        <th width=10%>Environment</th>
                        <th width=5%>Day</th>
                        <th width=5%>Swings</th>
                        <th width=5%>Mids</th>
                        <th id="notes">Notes</th>
                    </tr>
                    <tr>
                        <td>Hub</td>
                        <td id={values["-DAYS1-"]}>{values["-DAYS1-"]}</td>
                        <td id={values["-SWINGS1-"]}>{values["-SWINGS1-"]}</td>
                        <td id={values["-MIDS1-"]}>{values["-MIDS1-"]}</td>
                        <td></td>
                    </tr>
                    <tr>
                        <td>G</td>
                        <td id={values["-DAYS2-"]}>{values["-DAYS2-"]}</td>
                        <td id={values["-SWINGS2-"]}>{values["-SWINGS2-"]}</td>
                        <td id={values["-MIDS2-"]}>{values["-MIDS2-"]}</td>
                        <td></td>
                    </tr>
                    <tr>
                        <td>G</td>
                        <td id={values["-DAYS3-"]}>{values["-DAYS3-"]}</td>
                        <td id={values["-SWINGS3-"]}>{values["-SWINGS3-"]}</td>
                        <td id={values["-MIDS3-"]}>{values["-MIDS3-"]}</td>
                        <td></td>
                    </tr>
                    <tr>
                        <td>DAF</td>
                        <td id={values["-DAYS4-"]}>{values["-DAYS4-"]}</td>
                        <td id={values["-SWINGS4-"]}>{values["-SWINGS4-"]}</td>
                        <td id={values["-MIDS4-"]}>{values["-MIDS4-"]}</td>
                        <td></td>
                    </tr>
                    <tr>
                        <td>DAF</td>
                        <td id={values["-DAYS5-"]}>{values["-DAYS5-"]}</td>
                        <td id={values["-SWINGS5-"]}>{values["-SWINGS5-"]}</td>
                        <td id={values["-MIDS5-"]}>{values["-MIDS5-"]}</td>
                        <td></td>
                    </tr>
                    <tr>
                        <td>DAF</td>
                        <td id={values["-DAYS6-"]}>{values["-DAYS6-"]}</td>
                        <td id={values["-SWINGS6-"]}>{values["-SWINGS6-"]}</td>
                        <td id={values["-MIDS6-"]}>{values["-MIDS6-"]}</td>
                        <td></td>
                    </tr>
                    <tr>
                        <td>DAF</td>
                        <td id={values["-DAYS7-"]}>{values["-DAYS7-"]}</td>
                        <td id={values["-SWINGS7-"]}>{values["-SWINGS7-"]}</td>
                        <td id={values["-MIDS7-"]}>{values["-MIDS7-"]}</td>
                        <td></td>
                    </tr>
                    <tr>
                        <td>DAF</td>
                        <td id={values["-DAYS8-"]}>{values["-DAYS8-"]}</td>
                        <td id={values["-SWINGS8-"]}>{values["-SWINGS8-"]}</td>
                        <td id={values["-MIDS8-"]}>{values["-MIDS8-"]}</td>
                        <td></td>
                    </tr>
                    <tr>
                        <td>DAF</td>
                        <td id={values["-DAYS9-"]}>{values["-DAYS9-"]}</td>
                        <td id={values["-SWINGS9-"]}>{values["-SWINGS9-"]}</td>
                        <td id={values["-MIDS9-"]}>{values["-MIDS9-"]}</td>
                        <td></td>
                    </tr>
                    <tr>
                        <td>DAF</td>
                        <td id={values["-DAYS10-"]}>{values["-DAYS10-"]}</td>
                        <td id={values["-SWINGS10-"]}>{values["-SWINGS10-"]}</td>
                        <td id={values["-MIDS10-"]}>{values["-MIDS10-"]}</td>
                        <td></td>
                    </tr>
                    <tr>
                        <td>Ingest</td>
                        <td id={values["-DAYS11-"]}>{values["-DAYS11-"]}</td>
                        <td id={values["-SWINGS11-"]}>{values["-SWINGS11-"]}</td>
                        <td id={values["-MIDS11-"]}>{values["-MIDS11-"]}</td>
                        <td></td>
                    </tr>
                </table>
                <br><br><br><br>
                <p>For questions regarding platform operations and system status, please post and tag @PSE in the <a href=">Operations Teams channel</a><p>
                <br><br>
                <p>To submit a request / create a ticket for support please email to the appropriate address:</p>
                <ul>
                    <li>Vantor Hub: <a href=""></a></li>
                </ul>
                <br><br>
                <p>Here is the link to track all <a href="">Defects</a><p>
                </body>
                <br><br><br><br>
                <footer>
                Regards,<br>
                David Faidley<br>
                <a href="mailto:david.faidley@vantor.com">david.faidley@com</a><br>
                </footer>
            </HTML>
            """
        newMail.To = ""
        newMail.Subject = f"Report for {runDate:%m-%d-%Y}"
        newMail.display()
        break

window.close()