import requests
from bs4 import BeautifulSoup
import os
from urllib.parse import urljoin
 
# The URL of the website you want to scrape
url = "http://books.toscrape.com/"
 
# Create a directory to save the images if it doesn't exist
if not os.path.exists("images"):
    os.makedirs("images")
 
# Send an HTTP GET request to the URL
response = requests.get(url)
 
# Parse the HTML content
soup = BeautifulSoup(response.text, 'html.parser')
 
# Find all <img> tags
image_tags = soup.find_all('img')
 
# Loop through each image tag to download the image
for img in image_tags:
    # Get the value of the 'src' attribute
    img_url = img.get('src')
   
    if img_url:
        # Construct an absolute URL if the src is a relative path
        img_url = urljoin(url, img_url)
       
        try:
            # Send a request to the image URL to get its content
            img_data = requests.get(img_url).content
           
            # Get the file name from the URL
            img_name = os.path.basename(img_url)
           
            # Create the full path for the new file
            img_path = os.path.join("images", img_name)
           
            # Save the image content to a file
            with open(img_path, 'wb') as f:
                f.write(img_data)
           
            print(f"Downloaded and saved: {img_name}")
           
        except requests.exceptions.RequestException as e:
            print(f"Could not download {img_url}: {e}")
 
print("Image scraping complete.")
 