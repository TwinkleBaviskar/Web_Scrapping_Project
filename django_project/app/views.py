from django.shortcuts import render
import pandas as pd
import os


def home(request):
    """Home page view"""
    return render(request, 'home.html')


def quotes_list(request):
    """Display all quotes from CSV"""
    # Path to the CSV file (in parent directory)
    csv_path = os.path.join(os.path.dirname(__file__), '../../quotes.csv')

    # Try to read from CSV
    try:
        df = pd.read_csv(csv_path)
        quotes_data = df.to_dict('records')

        # Prepare context
        context = {
            'quotes': quotes_data,
            'source': 'CSV File',
            'total_quotes': len(quotes_data)
        }

    except FileNotFoundError:
        # If CSV doesn't exist, show error message
        context = {
            'quotes': [],
            'source': 'No data found',
            'total_quotes': 0,
            'error': 'No quotes found. Please run the scraper first (python scraper.py)'
        }

    return render(request, 'quotes_list.html', context)