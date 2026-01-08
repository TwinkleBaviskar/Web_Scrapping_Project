# 📚 Quotes Scraping Project

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Django](https://img.shields.io/badge/Django-4.2-green)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4.12-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

A complete web scraping pipeline that extracts quotes from [quotes.toscrape.com](https://quotes.toscrape.com) and displays them in a beautiful Django web application.

## ✨ Features

- 🔍 **Web Scraping** - Automatically scrapes quotes, authors, tags, and profile URLs
- 💾 **Data Storage** - Stores data in both CSV format and SQLite database
- 🌐 **Web Interface** - Clean, responsive Django web application
- 🔄 **Duplicate Prevention** - Intelligent database design prevents duplicate entries
- 📱 **Responsive Design** - Works on desktop and mobile devices
- 🎨 **Beautiful UI** - Modern, user-friendly interface with gradient designs

## 📋 Project Overview

This project implements a complete web scraping solution that:
1. Scrapes data from 10+ pages of quotes.toscrape.com
2. Stores the data in CSV and SQLite database
3. Presents the data through a Django web application
4. Implements proper database schema with relationships
5. Prevents duplicate data entries

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/quotes-scraping-project.git
cd quotes-scraping-project
```
### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Scraper
```bash
python scraper.py
```
This will:

* Scrape 10 pages from quotes.toscrape.com

* Create quotes.csv file

* Create quotes.db SQLite database

### Step 4: Set Up Django Application
```bash
cd django_project
python manage.py migrate
python manage.py runserver
```
### Step 5: Access the Application
🌐 Homepage: http://127.0.0.1:8000

📖 Quotes Page: http://127.0.0.1:8000/quotes/

🔐 Admin Panel: http://127.0.0.1:8000/admin/

### Step 6: Create Admin User (Optional)
```bash
python manage.py createsuperuser
```


📁 **Project Structure**
```bash
    quotes-scraping-project/
    ├── scraper.py              # Main scraping script
    ├── quotes.csv              # Generated CSV file with scraped data
    ├── quotes.db               # SQLite database file
    ├── requirements.txt        # Python dependencies
    ├── README.md              # This file
    └── django_project/        # Django web application
        ├── manage.py          # Django command-line utility
        ├── django_project/
        │   ├── __init__.py
        │   ├── settings.py    # Django settings
        │   ├── urls.py        # URL routing
        │   ├── wsgi.py        # WSGI configuration
        │   └── asgi.py        # ASGI configuration
        └── app/
            ├── __init__.py
            ├── apps.py        # App configuration
            ├── models.py      # Database models (Author, Quote)
            ├── views.py       # Application views
            ├── admin.py       # Admin panel configuration
            ├── tests.py       # Test cases
            └── templates/     # HTML templates
                ├── home.html      # Homepage template
                └── quotes_list.html  # Quotes listing template
```
📊 **Database Schema**
authors table
```bash
CREATE TABLE authors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    profile_url TEXT
);
```

quotes table
```bash
CREATE TABLE quotes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT NOT NULL,
    author_id INTEGER,
    tags TEXT,
    FOREIGN KEY (author_id) REFERENCES authors(id)
);
```
## 🛠️ Technical Implementation

### 🔍 Web Scraper Features
- ✅ **Pagination handling** (scrapes 10+ pages)
- ✅ **Error handling and retry logic**
- ✅ **Respectful crawling** (delays between requests)
- ✅ **Data validation and cleaning**
- ✅ **CSV and database export**

### 🌐 Django Application Features
- ✅ MVC architecture
- ✅ Template inheritance
- ✅ Static file serving
- ✅ Admin interface
- ✅ Responsive design
- ✅ Data validation

## 🔧 Customization

### Scraping More Pages
Edit `scraper.py`:

```python
# Change num_pages parameter
scraper.run(num_pages=20)  # Scrape 20 pages instead of 10
```
### Changing Database
Edit `django_project/django_project/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',  # Switch to PostgreSQL
        'NAME': 'quotes_db',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```
### Modifying UI
Edit templates in `django_project/app/templates/`:

- `home.html` – Homepage layout
- `quotes_list.html` – Quotes display page

## 📈 Expected Output

After running the scraper, you should have:

- ✅ quotes.csv with ~100 quotes (10 pages × 10 quotes per page)
- ✅ quotes.db SQLite database with normalized data
- ✅ Web application displaying all scraped data

## 🐛 Troubleshooting

### Common Issues

**"No module named 'django'"**
```bash
pip install django==4.2.7
```
bash
pip install django==4.2.7
Database connection errors

bash
# Delete old database and re-run scraper
rm quotes.db
python scraper.py
cd django_project
python manage.py migrate
Port 8000 already in use

bash
python manage.py runserver 8080  # Use port 8080 instead
CSV file not found

bash
# Make sure you're in the correct directory
cd /path/to/project
python scraper.py
Debugging Scripts
Check database contents:

bash
python -c "import sqlite3; conn = sqlite3.connect('quotes.db'); cursor = conn.cursor(); cursor.execute('SELECT COUNT(*) FROM quotes'); print(f'Quotes in DB: {cursor.fetchone()[0]}')"
Check CSV file:

bash
python -c "import pandas as pd; df = pd.read_csv('quotes.csv'); print(f'Rows in CSV: {len(df)}'); print(df.head())"
🧪 Running Tests
To run the test suite:

bash
cd django_project
python manage.py test

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

- Fork the repository
- Create your feature branch (`git checkout -b feature/AmazingFeature`)
- Commit your changes (`git commit -m 'Add some AmazingFeature'`)
- Push to the branch (`git push origin feature/AmazingFeature`)
- Open a Pull Request

## 📄 License

This project is licensed under the MIT License – see the LICENSE file for details.

---
## 🙏 Acknowledgments

- Quotes to Scrape for providing the scraping target
- Django team for the excellent web framework
- BeautifulSoup developers for the HTML parsing library

---

## 📞 Support

If you encounter any problems or have questions:

- Check the Troubleshooting section
- Open an Issue
- Email: your.email@example.com

---

## 🌟 Show Your Support

Give a ⭐️ if this project helped you!


