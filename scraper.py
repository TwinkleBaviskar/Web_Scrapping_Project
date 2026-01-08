import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3
from urllib.parse import urljoin
import time

class QuotesScraper:
    def __init__(self, base_url="https://quotes.toscrape.com/"):
        self.base_url = base_url
        self.quotes_data = []
        self.conn = None
        
    def get_soup(self, url):
        """Get BeautifulSoup object from URL"""
        try:
            response = requests.get(url)
            response.raise_for_status()
            return BeautifulSoup(response.text, 'html.parser')
        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    def extract_quote_data(self, quote_div):
        """Extract data from a single quote div"""
        try:
            # Extract quote text
            text = quote_div.find('span', class_='text').get_text(strip=True)
            
            # Extract author
            author = quote_div.find('small', class_='author').get_text(strip=True)
            
            # Extract tags
            tags_div = quote_div.find('div', class_='tags')
            tags = [tag.get_text(strip=True) for tag in tags_div.find_all('a', class_='tag')]
            
            # Extract author profile URL
            author_link = quote_div.find('a', href=True, string='(about)')
            author_profile = urljoin(self.base_url, author_link['href']) if author_link else ""
            
            return {
                'quote': text,
                'author': author,
                'tags': ', '.join(tags),
                'author_profile': author_profile
            }
        except AttributeError as e:
            print(f"Error extracting quote data: {e}")
            return None
    
    def scrape_pages(self, num_pages=10):
        """Scrape multiple pages"""
        print(f"Starting to scrape {num_pages} pages...")
        
        for page in range(1, num_pages + 1):
            print(f"Scraping page {page}...")
            
            if page == 1:
                url = self.base_url
            else:
                url = f"{self.base_url}page/{page}/"
            
            soup = self.get_soup(url)
            if not soup:
                print(f"Failed to get page {page}")
                continue
            
            # Find all quote divs
            quote_divs = soup.find_all('div', class_='quote')
            
            for quote_div in quote_divs:
                quote_data = self.extract_quote_data(quote_div)
                if quote_data:
                    self.quotes_data.append(quote_data)
            
            time.sleep(0.5)  # Be polite to the server
        
        print(f"Scraping complete! Found {len(self.quotes_data)} quotes.")
        return self.quotes_data
    
    def save_to_csv(self, filename='quotes.csv'):
        """Save scraped data to CSV"""
        df = pd.DataFrame(self.quotes_data)
        df.to_csv(filename, index=False, encoding='utf-8')
        print(f"Data saved to {filename}")
        return df
    
    def setup_database(self, db_name='quotes.db'):
        """Setup SQLite database with proper schema"""
        self.conn = sqlite3.connect(db_name)
        cursor = self.conn.cursor()
        
        # Create tables
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS authors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                profile_url TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS quotes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                author_id INTEGER,
                tags TEXT,
                FOREIGN KEY (author_id) REFERENCES authors(id)
            )
        ''')
        
        self.conn.commit()
        print(f"Database {db_name} setup complete")
        return self.conn
    
    def save_to_database(self):
        """Save scraped data to database, avoiding duplicates"""
        if not self.conn:
            self.setup_database()
        
        cursor = self.conn.cursor()
        
        for quote in self.quotes_data:
            # Insert or get author
            cursor.execute('''
                INSERT OR IGNORE INTO authors (name, profile_url) 
                VALUES (?, ?)
            ''', (quote['author'], quote['author_profile']))
            
            # Get author id
            cursor.execute('SELECT id FROM authors WHERE name = ?', (quote['author'],))
            result = cursor.fetchone()
            if result:
                author_id = result[0]
            else:
                continue
            
            # Insert quote (check for duplicates by text and author)
            cursor.execute('''
                INSERT OR IGNORE INTO quotes (text, author_id, tags)
                SELECT ?, ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM quotes 
                    WHERE text = ? AND author_id = ?
                )
            ''', (quote['quote'], author_id, quote['tags'], quote['quote'], author_id))
        
        self.conn.commit()
        print(f"Saved {len(self.quotes_data)} quotes to database")
    
    def run(self, num_pages=10):
        """Run the complete scraping pipeline"""
        self.scrape_pages(num_pages)
        self.save_to_csv()
        self.save_to_database()
        if self.conn:
            self.conn.close()
        print("All tasks completed successfully!")

if __name__ == "__main__":
    scraper = QuotesScraper()
    scraper.run(num_pages=10)