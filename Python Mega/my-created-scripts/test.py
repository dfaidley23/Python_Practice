import win32com.client as win32
from atlassian import Confluence
from dotenv import load_dotenv
import os
from bs4 import BeautifulSoup as bs
from docx import Document
from html4docx import HtmlToDocx
from datetime import datetime as dt
from pathlib import Path


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def format_bullet_points(text_content):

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
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~


# confluence section
load_dotenv()

Today = dt.now()

PAT_Token = os.getenv("Token")
page_ID = ""

confluence = Confluence(
    url="https://confluence.com",
    token=PAT_Token,
    cloud=False
)

confluence_page = confluence.get_page_by_id(page_id=page_ID, expand="body.storage")
html_content = confluence_page["body"]["storage"]["value"]
soup = bs(html_content, "html5lib")
panel_macros = soup.find_all("ac:structured-macro", {"ac:name": "panel"})

for panel in panel_macros:
    body = panel.find("ac:rich-text-body") or panel
    
    clean_text = body.get_text(separator=" ", strip=True)
    print(clean_text)


# word builder
doc = Document()
style_bullet = doc.styles["List Bullet"]
style_bullet.font.name = "Aptos"
parser = HtmlToDocx()
html_Accomplishments = format_bullet_points(clean_text)
html_AI_Automation_PIH = format_bullet_points(clean_text)
html_Challenges = format_bullet_points(clean_text)
html_Priorities = format_bullet_points(clean_text)
html_Kudos = format_bullet_points(clean_text)
html_string =  f"""\
    <HTML>
    <body>
    <p style="margin-left: 50%; font-size: 15px; font-family: aptos">David Faidley | Engineering | {Today:%m-%d-%Y}</p>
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
    <p style="background-color: #600080; font-size: 15px; font-family: aptos"><strong>Kudos:</strong></p>
    {html_Kudos}
    <br>
    </body>
    </HTML>
    """
parser.add_html_to_document(html_string, doc)
file_name = f"WAN_{Today:%m-%d-%Y}.docx"
file_path = Path(rf"C:/Users/da026799/Documents/WANs/{file_name}")

doc.save(file_path)

# outlook email builder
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
    mail.Attachments.Add(str(file_path))
    mail.Display()
except Exception as e:
    print(f"An error occurred: {e}")