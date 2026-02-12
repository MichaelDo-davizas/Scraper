"""
Ben's Bites RSS Feed Scraper
Follows architecture/sop_bensbites_scraper.md
"""

import feedparser
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from bs4 import BeautifulSoup
import sys

def scrape_bensbites():
    """
    Scrape Ben's Bites newsletter via RSS feed
    Returns dict with source, scraped_at, and articles list
    """
    print("🔍 Scraping Ben's Bites RSS feed...")
    
    try:
        # Fetch RSS feed
        feed_url = "https://www.bensbites.com/feed"
        feed = feedparser.parse(feed_url)
        
        # Check for errors
        if feed.bozo:
            print(f"⚠️  Warning: RSS feed may be malformed (bozo={feed.bozo})")
        
        if not feed.entries:
            print("❌ No entries found in RSS feed")
            return create_empty_result()
        
        print(f"✅ Found {len(feed.entries)} entries in RSS feed")
        
        # Process entries
        articles = []
        cutoff_time = datetime.now(timezone.utc) - timedelta(hours=24)
        
        for entry in feed.entries:
            try:
                # Extract data
                title = entry.get('title', 'Untitled')
                url = entry.get('link', '')
                
                # Parse published date
                published_parsed = entry.get('published_parsed')
                if published_parsed:
                    published_date = datetime(*published_parsed[:6], tzinfo=timezone.utc)
                else:
                    print(f"⚠️  No published date for: {title}")
                    continue
                
                # Filter to last 24 hours
                if published_date < cutoff_time:
                    continue
                
                # Extract summary (strip HTML)
                summary = entry.get('summary', '')
                if summary:
                    soup = BeautifulSoup(summary, 'html.parser')
                    summary = soup.get_text()
                    # Truncate to 300 chars
                    if len(summary) > 300:
                        summary = summary[:297] + '...'
                
                # Get author
                author = entry.get('author', 'Ben Tossell')
                
                # Generate ID from URL slug
                article_id = generate_id_from_url(url, 'bensbites')
                
                # Create article object
                article = {
                    'id': article_id,
                    'source': 'ben_bites',
                    'title': title,
                    'url': url,
                    'published_date': published_date.isoformat(),
                    'summary': summary,
                    'author': author,
                    'thumbnail': entry.get('media_thumbnail', [{}])[0].get('url') if entry.get('media_thumbnail') else None,
                    'scraped_at': datetime.now(timezone.utc).isoformat()
                }
                
                articles.append(article)
                
            except Exception as e:
                print(f"⚠️  Error processing entry: {e}")
                continue
        
        print(f"✅ Processed {len(articles)} articles from last 24 hours")
        
        # Create result
        result = {
            'source': 'ben_bites',
            'scraped_at': datetime.now(timezone.utc).isoformat(),
            'articles': articles
        }
        
        # Save to file
        save_result(result, 'bensbites_raw.json')
        
        return result
        
    except Exception as e:
        print(f"❌ Error scraping Ben's Bites: {e}")
        save_error(str(e), 'bensbites_error.txt')
        return create_empty_result()

def generate_id_from_url(url, prefix):
    """Generate unique ID from URL slug"""
    try:
        # Extract slug from URL (e.g., /p/vibe-coding-is-old-now)
        parts = url.rstrip('/').split('/')
        slug = parts[-1] if parts else 'unknown'
        return f"{prefix}_{slug}"
    except:
        return f"{prefix}_{hash(url)}"

def create_empty_result():
    """Create empty result structure"""
    return {
        'source': 'ben_bites',
        'scraped_at': datetime.now(timezone.utc).isoformat(),
        'articles': []
    }

def save_result(result, filename):
    """Save result to .tmp directory"""
    try:
        tmp_dir = Path(__file__).parent.parent / '.tmp'
        tmp_dir.mkdir(exist_ok=True)
        
        filepath = tmp_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        print(f"💾 Saved to: {filepath}")
    except Exception as e:
        print(f"❌ Error saving result: {e}")

def save_error(error_msg, filename):
    """Save error to .tmp directory"""
    try:
        tmp_dir = Path(__file__).parent.parent / '.tmp'
        tmp_dir.mkdir(exist_ok=True)
        
        filepath = tmp_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            timestamp = datetime.now(timezone.utc).isoformat()
            f.write(f"[{timestamp}] {error_msg}\n")
        
        print(f"💾 Error logged to: {filepath}")
    except Exception as e:
        print(f"❌ Error saving error log: {e}")

if __name__ == '__main__':
    result = scrape_bensbites()
    print(f"\n📊 Summary:")
    print(f"   Source: {result['source']}")
    print(f"   Articles: {len(result['articles'])}")
    print(f"   Scraped at: {result['scraped_at']}")
    
    if result['articles']:
        print(f"\n📰 Latest article:")
        latest = result['articles'][0]
        print(f"   Title: {latest['title']}")
        print(f"   URL: {latest['url']}")
        print(f"   Published: {latest['published_date']}")
