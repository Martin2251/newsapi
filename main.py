# Install required packages first:
# pip install newsapi-python python-dotenv

from newsapi import NewsApiClient
import sys
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
api_key = os.getenv('NEWS_API_KEY')

# Check if API key exists
if not api_key:
    print("ERROR: NEWS_API_KEY not found!")
    print("Please create a .env file with: NEWS_API_KEY=your_actual_api_key")
    sys.exit(1)

# Initialize the client with your API key
try:
    newsapi = NewsApiClient(api_key=api_key)
    print("NewsAPI client initialized successfully")
    print(f"Using API key: {api_key[:8]}...")  # Show only first 8 characters for security
except Exception as e:
    print(f"Error initializing NewsAPI client: {e}")
    sys.exit(1)

# Try different approaches to get headlines
try:
    # Method 1: Try without country filter first
    print("Method 1: Fetching top headlines (no country filter)...")
    top_headlines = newsapi.get_top_headlines(language='en')
    
    if top_headlines['status'] == 'ok':
        print(f"Method 1 - Found {top_headlines['totalResults']} articles")
        if top_headlines['totalResults'] > 0:
            for i, article in enumerate(top_headlines["articles"][:5], 1):  # Show first 5
                title = article["title"]
                print(f"Article {i}: {title}")
                print("-" * 50)
        else:
            print("No articles found with Method 1")
    
    print("\nMethod 3: Fetching everything...")
    everything = newsapi.get_everything(q='news', language='en', sort_by='publishedAt')
    
    if everything['status'] == 'ok':
        print(f"Method 3 - Found {everything['totalResults']} articles")
        if everything['totalResults'] > 0:
            for i, article in enumerate(everything["articles"][:5], 1):
                title = article["title"]
                print(f"Article {i}: {title}")
                print("-" * 50)
        else:
            print("No articles found with Method 3")
    
    # Debug: Print full response for the original query
    print("\nDEBUG: Full response for original query:")
    debug_response = newsapi.get_top_headlines(language='en', country='in')
    print(f"Status: {debug_response['status']}")
    print(f"Total Results: {debug_response['totalResults']}")
    if 'message' in debug_response:
        print(f"Message: {debug_response['message']}")
        
except Exception as e:
    print(f"Error fetching news: {e}")
    print(f"Error type: {type(e).__name__}")