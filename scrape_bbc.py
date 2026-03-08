import requests
from bs4 import BeautifulSoup

# BBC article link
url = "https://www.bbc.com/news/articles/c05v28eqjyvo"

# Website request
response = requests.get(url)

# HTML parse
soup = BeautifulSoup(response.text, "html.parser")

# Title
title = soup.find("title").text

# Article text
paragraphs = soup.find_all("p")

article = ""
for p in paragraphs:
    article += p.get_text()

print("Title:", title)
print("\nArticle:\n", article)