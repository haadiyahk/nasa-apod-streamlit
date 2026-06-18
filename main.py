import os
from dotenv import load_dotenv
import requests 
import streamlit as st 

load_dotenv()
api_key = os.getenv("NASA_API_KEY")

url = "https://api.nasa.gov/planetary/apod?"\
    f"api_key={api_key}" 

# get the request data as a dictionary(json obj)
response1 = requests.get(url)
data = response1.json()

#extract image title, url and explanation from the data
image_title = data['title']
image_url = data['url']
explanation = data['explanation']

#download the image as a file
image_filepath = "image.png"

# get the request dta for the image 
response2 = requests.get(image_url)

#open the file in write binary mode (wb) and write the content of the response to the file
with open (image_filepath,"wb") as file:
    file.write (response2.content)

#display the image and its title and explanation using streamlit
st.title(image_title)
st.image(image_filepath)
st.write(explanation)

