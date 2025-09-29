import requests
from bs4 import BeautifulSoup
html_content = """
<table>
  <tr>
    <th>Header 1</th>
    <th>Header 2</th>
  </tr>
  <tr>
    <td>Data 1A</td>
    <td>Data 1B</td>
  </tr>
  <tr>
    <td>Data 2A</td>
    <td>Data 2B</td>
  </tr>
</table>
"""
soup = BeautifulSoup(html_content,'html.parser')

table = soup.find('table')

rows = table.find_all('tr')

for row in rows:
    cells = row.find_all(['td','th'])
    cell_texts = [cell.get_text(strip = True) for cell in cells]
    print(cell_texts)