import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text,'html.parser')

title = soup.title
print(f"The title of the page is {title.string}")