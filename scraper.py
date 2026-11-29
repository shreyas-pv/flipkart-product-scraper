import requests
from bs4 import BeautifulSoup
import pandas as pd


# Lists to store product details
product_name = []
product_prices = []
product_description = []
product_rating = []


# Scrape the first three pages of Flipkart search results
for i in range(1, 4):

    url = "https://www.flipkart.com/search?q=mobiles+under+50000&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page=" + str(i)

    web = requests.get(url)

    # Parse the webpage HTML
    soup = BeautifulSoup(web.content, "lxml")

    # Find the main product section
    box = soup.find("div", class_="QSCKDh dLgFEE")

    # Extract product names
    names = box.find_all("div", class_="RG5Slk")

    for i in names:
        name = i.text
        product_name.append(name)

    # Extract product prices
    prices = box.find_all("div", class_="hZ3P6w DeU9vF")

    for i in prices:
        name = i.text
        product_prices.append(name)

    # Extract product descriptions
    desc = box.find_all("ul", class_="HwRTzP")

    for i in desc:
        name = i.text
        product_description.append(name)

    # Extract product ratings
    ratings = box.find_all("div", class_="MKiFS6")

    for i in ratings:
        name = i.text
        product_rating.append(name)


# Create a DataFrame using the extracted data
df = pd.DataFrame({
    "product_name": product_name,
    "Price": product_prices,
    "Description": product_description,
    "Ratings": product_rating
})

# Display the extracted data
print(df)

# Check the number of extracted items in each list
print("Names:", len(product_name))
print("Prices:", len(product_prices))
print("Descriptions:", len(product_description))
print("Ratings:", len(product_rating))


# Save the data to a CSV file
# df.to_csv("List of Flipkart mobiles under 50k.csv", index=False, encoding="utf-8-sig")
