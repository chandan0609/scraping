import requests
from bs4 import BeautifulSoup

html_content = """
<div id="main-content">
  <h1 class="post-title">This is the Blog Post Title</h1>
  <p>This is some content.</p>
</div>
 
<div id="sidebar">
  <p>Some other content.</p>
</div>
"""

soup = BeautifulSoup(html_content,'html.parser')

main_content_div = soup.find(id="main-content")
print(f'Content ID found: {main_content_div.name}')

post_title = main_content_div.find(class_="post-title")
print(f"The post title is: {post_title.text}")