from bs4 import BeautifulSoup

html = """
<html>
    <head>
        <title>Example Domain</title>
    </head>
    <body>
        <p>This domain is for use in documentation examples.</p>
    </body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")

title = soup.find("title")
paragraph = soup.find("p")

print("Title:", title.get_text())
print("Paragraph:", paragraph.get_text())
