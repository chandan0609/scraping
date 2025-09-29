import requests
from bs4 import BeautifulSoup
 
html_content = """
<p>This is a paragraph.</p>
<p>
  <b>This is bold text</b>
  and some regular text just another data.
</p>
"""
 
soup = BeautifulSoup(html_content, 'html.parser')
 
# Find the <b> tag
bold_tag = soup.find('b')
 
# Get the text that comes immediately after the bold tag
next_content = bold_tag.next_sibling
print(f"The text after the bold tag is: {repr(next_content)}")