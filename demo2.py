import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text,'html.parser')

#find all <a> tags(links)
links = soup.find_all('a')

#iterate through the links and print the 'href'attribute
for link in links:
    href = link.get('href')
    print(href)