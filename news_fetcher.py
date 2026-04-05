import streamlit as st
import requests

# Pulls the key securely from Streamlit's hidden vault
NEWS_API_KEY = st.secrets["NEWS_API_KEY"]

# ... rest of your code stays exactly the same
def fetch_api_news(query_type, limit=6):
    """Fetches US or true Global news using NewsAPI."""
    
    if query_type == "global":
        # Uses international sources for a worldwide perspective
        url = f"https://newsapi.org/v2/top-headlines?sources=bbc-news,reuters,al-jazeera-english&apiKey={NEWS_API_KEY}&pageSize={limit * 2}"
        flag = '🌍'
    else:
        # Fetches by specific country code (e.g., 'us')
        url = f"https://newsapi.org/v2/top-headlines?country={query_type}&apiKey={NEWS_API_KEY}&pageSize={limit * 2}"
        flag = '🇺🇸' if query_type == 'us' else '📰'

    try:
        res = requests.get(url, timeout=10)
        res.raise_for_status()
        articles = []
        for a in res.json().get('articles', []):
            img = a.get('urlToImage')
            if img: 
                articles.append({
                    'title': a.get('title', 'No Title'),
                    'source': a.get('source', {}).get('name', 'API News'),
                    'image_url': img,
                    'url': a.get('url', '#'),
                    'flag': flag
                })
            if len(articles) >= limit: 
                break
        return articles
    except Exception as e:
        print(f"NewsAPI Error: {e}")
        return []