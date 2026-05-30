import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com"

# Headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Send request
response = requests.get(url, headers=headers)

# Parse HTML
soup = BeautifulSoup(response.text, 'html.parser')

# Find all books
books = soup.find_all('article', class_='product_pod')

# Store data
data = []

# Extract title and price
for book in books:

    title = book.h3.a['title']

    price = book.find('p', class_='price_color').text

    # Convert £ to ₹
    price = "₹" + price.replace('£', '')

    data.append([title, price])

# Create dataframe
df = pd.DataFrame(data, columns=['Title', 'Price'])

# Save CSV with UTF encoding
df.to_csv('data.csv', index=False, encoding='utf-8-sig')

print(df)

print("Data Saved Successfully")

