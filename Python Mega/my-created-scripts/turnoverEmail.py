import win32com.client
import datetime as dt

Today = dt.date.today()
Day_Of_Week = dt.datetime.today().weekday()
Time = dt.datetime.now().time()

if Day_Of_Week < 5:
    if Time.hour >= 6 and Time.hour < 14:
        Shift = "Days"
    elif Time.hour >= 14 and Time.hour < 22:
        Shift = "Swings"
    elif Time.hour >= 22 or Time.hour <6:
        Shift = "Mids"
else:
    if Time.hour >= 6 and Time.hour < 18:
        Shift = "Days"
    elif Time.hour >= 18 or Time.hour < 6:
        Shift = "Mids"

const=win32com.client.constants
olMailItem = 0x0
obj = win32com.client.Dispatch("Outlook.Application")
newMail = obj.CreateItem(olMailItem)
newMail.Subject = f"{Shift} Shift {Today:%m-%d-%Y}"
newMail.HTMLBody = """\
    <HTML>
    <Header>
    Hello Team,
    </Header
    <br><br><br><br>
    <BODY>
        <strong>Commercial:</strong>
        <ul>
        <li>None.</li>
        </ul>
        <br>
        <strong>Ticket Notes:</strong>
        <ul>
        <li>None.</li>
        </ul>
        <br>
        <strong>Degradation/Outage Notes:</strong>
        <ul>
        <li>None.</li>
        </ul>
        <br>
        <strong>Team Notes:</strong>
        <ul>
        <li>None.</li>
        </ul>
        <br>
        <strong>Meeting Highlights:</strong>
        <ul>
        <li>None.</li>
        </ul>
        <br>
        <strong>Previous Shift Notes:</strong>
        <ul>
        <li>None.</li>
        </ul>
        <br>
        <strong>Augments:</strong>
        <ul>
        <li>None.</li>
        </ul>
    </BODY>
    <br><br>
    <Footer>
    Regards,<br>
    David Faidley<br>
    <a href="mailto:"></a> <br>
    </Footer>
    </HTML>
    """
newMail.To = ""
newMail.display()