# Flipkart Product Scraper

A Python web scraping project that collects mobile phone details from Flipkart's search results for mobiles under ₹50,000.

## About the Project

This project uses Python web scraping to extract mobile product information from Flipkart. It fetches webpage content, parses the HTML and collects product names, prices, descriptions and ratings from search result pages.

The extracted information is organized into lists and combined into a Pandas DataFrame.

## Data Collected

- Product Name
- Price
- Description
- Rating

## Technologies Used

- **Python** – Used to write the scraping script.
- **Requests** – Fetches webpage content.
- **BeautifulSoup** – Parses HTML and extracts product information.
- **Pandas** – Organizes the extracted data into a DataFrame.
- **lxml** – HTML parser used with BeautifulSoup.

## How It Works

1. Sends requests to Flipkart's mobile search results pages.
2. Parses the webpage HTML using BeautifulSoup.
3. Locates the main product section.
4. Extracts product names, prices, descriptions and ratings.
5. Stores the extracted information in separate lists.
6. Combines the collected data into a Pandas DataFrame.
7. Displays the extracted data and the number of items collected for each field.

The scraper currently processes the first three pages. The page range can be changed in the script to explore additional pages.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/shreyas-pv/flipkart-product-scraper.git
```

### 2. Navigate to the Project Folder

```bash
cd flipkart-product-scraper
```

### 3. Install the Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Script

```bash
python scraper.py
```

## Data Source

[Flipkart – Mobile Search Results](https://www.flipkart.com/search?q=mobiles+under+50000)

Product information is collected from the search results webpage at the time the script is executed.

## Output

The extracted product information is organized into a Pandas DataFrame and displayed in the terminal.

The script also includes an optional CSV export statement that can be uncommented to save the extracted data as a CSV file.

## Note

The scraper depends on Flipkart's webpage structure. Changes to the website's HTML may affect the extraction process.
