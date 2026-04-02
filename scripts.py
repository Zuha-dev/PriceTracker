import os
import re
import requests
from bs4 import BeautifulSoup
import smtplib
from email.message import EmailMessage

# create the data folder
DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)  

# urls to track
urls = [
    "https://books.toscrape.com/catalogue/walt-disneys-alice-in-wonderland_777/index.html",
    "https://books.toscrape.com/catalogue/birdsong-a-story-in-pictures_975/index.html",
    "https://books.toscrape.com/catalogue/holidays-on-ice_167/index.html"
]

#Email function
def send_email(subject, body):
    sender = "YOUR_@gmail.com"
    password = "YOUR_APP_PASSWORD"
    receiver = "YOUR_@gmail.com"

    msg = EmailMessage()
    msg.set_content(body)
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = receiver

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(msg)
     
# Fetch product data      
def fetch_product_info(url):
    response = requests.get(url)
    response.encoding ="utf-8"
    soup = BeautifulSoup(response.text, "html.parser")
    title = soup.find("h1").text
    price_text = soup.find("p", class_="price_color").text
    price = float(price_text.replace("£",""))
    print("Title:",title)
    print("Price:",price)

    return title,price
    

# check and compare prices
def check_price(title, price, file_path):
    try:
        with open(file_path,"r") as f:
            content = f.read().strip()  
            if content == "":
                old_price = price
            else:
                old_price = float(content)
    except FileNotFoundError:
        old_price = price

    if price != old_price:   # version 6
        if price < old_price:
            print("price dropped")
            send_email("Price Drop Alert!", f"{title} is now £{price}")
        elif price > old_price:
            print("price increased")
    else:
        print("price unchanged")


    with open(file_path, "w") as f:
       f.write(str(price))
    
# main loop 
for url in urls:
    title, price = fetch_product_info(url)
    safe_title = re.sub (r'[^a-zA-Z0-9]', '_', title)
    file_path = os.path.join(DATA_DIR, safe_title + ".txt")
    check_price(title, price, file_path)
    print("-" * 30)



