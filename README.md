# ATB Market Smart Scraper & Analytics Tool

A high-performance Python-based scraper designed to monitor retail prices across the **ATB Market** chain. The tool bypasses modern anti-bot systems (Cloudflare) using TLS Fingerprinting and organizes unstructured web data into a clean, relational SQLite database.

## 🌟 Key Features
- **Anti-Bot Bypass**: Utilizes `curl_cffi` to impersonate browser TLS fingerprints (Chrome 110), successfully navigating Cloudflare protection.
- **Hybrid Data Extraction**: Merges coordinates from JSON API responses with store addresses parsed from HTML fragments.
- **Selective Monitoring**: Optimized for resource efficiency. Users can choose specific stores to monitor via `for_test_stores.json` instead of scraping the entire 360+ store network.
- **Relational Storage**: Automatically populates an SQLite database with normalized tables for Stores, Products, and Prices.

## 🛠 Tech Stack
- **Language**: Python 3.10+
- **Network**: `curl_cffi` (Advanced Request Impersonation)
- **Parsing**: `BeautifulSoup4` (LXML)
- **Database**: `SQLite3`
- **DevOps**: `Docker`

## 🚀 Quick Start with Docker

The project is fully containerized to ensure "it works on my machine" for everyone.

1. **Configure Stores**:
   Select the stores you wish to track from `all_atb_stores.json` and copy them into `for_test_stores.json`. This keeps the scraping process fast and focused.

2. **Build the Image**:
   ```bash
   docker build -t atb-scraper .

3. **Run the Scraper: Mount your current directory as a volume to ensure the SQLite database persists on your host machine:**:
   ```bash
   docker run -v "$(pwd):/app" atb-scraper
   
## 📊 Database & Analytics

All scraped data is structured into a relational SQLite database (`atb_market.db`). This allows for deep market analysis using standard SQL. You can find pre-written scripts for various reports in the `queries.sql` file.

### Quick Analysis Examples:

1. **Search for Specific Products**:
   Find all types of "Ice Cream" (Морозиво) across your selected stores, sorted by the lowest price:
   ```sql
   SELECT 
       p.name AS 'Product', 
       sp.price AS 'Current Price', 
       s.city AS 'City', 
       s.address AS 'Store Address' 
   FROM store_products sp
   JOIN products p ON sp.product_id = p.id
   JOIN stores s ON sp.store_id = s.id
   WHERE LOWER(p.name) LIKE '%морозиво%'
   ORDER BY sp.price ASC;
   
### 📂 Project Structure
scraper.py: Core logic for scraping, anti-bot bypass, and DB migration.

atb_market.db: The final SQLite database containing all parsed data.

all_atb_stores.json: Complete reference list of all ATB locations.

for_test_stores.json: Your active configuration file for selective scraping.

cities_unique.json: List of unique cities identified during the process.

atb_products_store_XXX_raw.json: Raw product data collected directly from the source.

atb_products_store_XXX_unique.json: Processed unique product entries for specific stores.

data_store_XXX/: Directories containing cached local data for specific store IDs.

queries.sql: A collection of useful SQL scripts for data analysis.

requirements.txt: List of Python dependencies with pinned versions.

Dockerfile: Instructions for building the Docker container.