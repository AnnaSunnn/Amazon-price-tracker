from bs4 import BeautifulSoup
import os
from dotenv import load_dotenv
load_dotenv(dotenv_path=".env")
SMinfo=os.getenv("SMTP_ADDRESS")
EMAIL=os.getenv("EMAIL_ADDRESS")
Pass=os.getenv("EMAIL_PASSWORD")

import requests
import smtplib
my_cookies = {
#yourcookies
}
headers={
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Priority": "u=0, i",
    "Sec-Ch-Ua-Mobile": "?0",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "cross-site",
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
    "Accept-Language":"uk-UA,uk;q=0.9,en-US;q=0.8,en;q=0.7",
    "Connection": "keep-alive"
}
BUY_PRICE = 1000
URL="https://www.amazon.de/Apple-iPhone-17e-256GB-Display/dp/B0GQVG8S7V/ref=lp_1384526031_1_2?pf_rd_p=b7b797ed-078a-4a5b-91a4-303c74775994&pf_rd_r=B48WTBXZXXJ88VMG6B3E&sbo=RZvfv%2F%2FHxDF%2BO5021pAnSA%3D%3D&th=1"
# Send a request to Amazon and get the page HTML
response=requests.get(url=URL,cookies=my_cookies, headers=headers)
website=response.text
soup=BeautifulSoup(website, "html.parser")
# Find the product price on the page and convert it to a float
price_whole = soup.find("span", class_="a-price-whole")
price=float(price_whole.getText())
print(price)
title = soup.find(id="productTitle").getText()
print(title)
#MAIL alert

if price<BUY_PRICE:
    message = f"{title} is on sale for {price}!"
    with smtplib.SMTP(SMinfo, 587) as conntection:
        conntection.starttls()
        conntection.login(EMAIL, password=Pass)
        conntection.sendmail(from_addr=EMAIL,
                             to_addrs="your_email",
                             msg=f"Subject:Amazon Price Alert\n\n  {message}\n{URL}".encode("utf-8"))

