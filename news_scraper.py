import feedparser
from bs4 import BeautifulSoup

def get_indian_news(limit=15):
    """Robust RSS scraper for top Indian news networks."""
    feeds = [
        ("https://timesofindia.indiatimes.com/rssfeeds/-2128936835.cms", "Times of India"),
        ("https://feeds.feedburner.com/ndtvnews-india-news", "NDTV")
    ]
    
    articles = []
    for feed_url, source_name in feeds:
        parsed_feed = feedparser.parse(feed_url)
        for entry in parsed_feed.entries:
            if len(articles) >= limit:
                return articles
                
            img_url = 'https://via.placeholder.com/420x250/FFEBEE/F44336?text=India+News'
            if hasattr(entry, 'description'):
                soup = BeautifulSoup(entry.description, 'html.parser')
                img_tag = soup.find('img')
                if img_tag and img_tag.get('src'):
                    img_url = img_tag['src']
            
            articles.append({
                'title': entry.title,
                'source': source_name,
                'image_url': img_url,
                'url': entry.link,
                'flag': '🇮🇳'
            })
            
    return articles