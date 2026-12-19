import win32com.client
from datetime import datetime as dt, timedelta

Today = dt.now()
End_Of_Week = Today + timedelta(days=(7 - Today.weekday()))

const=win32com.client.constants
olMailItem = 0x0
obj = win32com.client.Dispatch("Outlook.Application")
newMail = obj.CreateItem(olMailItem)
newMail.Subject = f"Engineering WAN {End_Of_Week:%m-%d-%Y}"
newMail.HTMLBody = """\
    <HTML>
    <head>
    <style>
        font-family: aptos;
    </style>
    <p style="font-size: 14.5">Name | Org | Date</p>
    </head>
    <br><br>
    <body style="font-size: 14.5">
        <p style="background-color: #600080"><strong>Accomplishments:</strong></p>
        <ul>
        <li style="margin-bottom: 10px">...</li>
        </ul>
        <br>
        <p style="background-color: #600080"><strong>AI | Automation | Process Improvement Highlights:</strong></p>
        <ul>
        <li style="margin-bottom: 10px">...</li>
        </ul>
        <br>
        <p style="background-color: #600080"><strong>Challenges:</strong></p>
        <ul>
        <li style="margin-bottom: 10px">...</li>
        </ul>
        <br>
        <p style="background-color: #600080"><strong>Priorities:</strong></p>
        <ul>
        <li style="margin-bottom: 10px">...</li>
        </ul>
        <br>
    </body>
    <br><br>
    <footer>
    Regards,<br>
    David Faidley<br>
    <a href="mailto:"></a> <br>
    </footer>
    </HTML>
    """
newMail.To = ""
newMail.display()