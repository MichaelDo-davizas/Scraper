"""
AI Rundown Web Scraper
Follows architecture/sop_airundown_scraper.md
"""

import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
import time

def scrape_airundown():
    """
    Scrape AI Rundown newsletter via web scraping
    Returns dict with source, scraped_at, and articles list
    """
    print("🔍 Scraping AI Rundown website...")
    
    try:
        # Fetch homepage
        url = "https://www.therundown.ai"
        headers = {
            'User-Agent': 'AI-News-Dashboard/1.0 (Educational Project)',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
        }
        
        # Add delay to be respectful
        time.sleep(2)
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        print(f"✅ Fetched homepage (status: {response.status_code})")
        
        # Parse HTML
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find articles using h3 headings (cleanest source of titles)
        articles = []
        
        # Strategy: find h3 headings which contain clean article titles,
        # then find the associated /p/ link nearby
        h3_headings = soup.find_all('h3')
        
        if not h3_headings:
            print("⚠️  No h3 headings found, trying fallback selectors")
            h3_headings = soup.find_all('h2')
        
        print(f"✅ Found {len(h3_headings)} potential article headings")
        
        # Process articles
        processed = []
        seen_urls = set()
        
        for idx, heading in enumerate(h3_headings[:15]):  # Limit to first 15
            try:
                title = heading.get_text(strip=True)
                if not title:
                    continue
                
                # Find the associated article URL
                # First check if the heading itself is wrapped in an <a>
                parent_link = heading.find_parent('a', href=lambda x: x and '/p/' in x)
                if parent_link:
                    url = parent_link.get('href', '')
                else:
                    # Look for a sibling or nearby <a> with /p/ link
                    # On therundown.ai, the <a> tag typically follows the heading
                    next_link = heading.find_next('a', href=lambda x: x and '/p/' in x)
                    if next_link:
                        url = next_link.get('href', '')
                    else:
                        # Also check inside the heading
                        inner_link = heading.find('a', href=lambda x: x and '/p/' in x)
                        if inner_link:
                            url = inner_link.get('href', '')
                        else:
                            continue
                
                if not url or '/p/' not in url:
                    continue
                
                # Make absolute URL
                if url.startswith('/'):
                    url = 'https://www.therundown.ai' + url
                
                # Skip duplicates
                if url in seen_urls:
                    continue
                seen_urls.add(url)
                
                # Try to extract the subtitle/summary from neighboring text
                summary = ''
                next_sibling = heading.find_next_sibling()
                if next_sibling:
                    text = next_sibling.get_text(strip=True)
                    # Filter out text that looks like another title or author
                    if text and not text.startswith('http') and len(text) > 10:
                        summary = text
                
                # If no summary from sibling, try to grab the "PLUS:" subtitle
                if not summary:
                    # Look at the heading's parent for a <p> tag
                    parent = heading.find_parent()
                    if parent:
                        p_tag = parent.find('p')
                        if p_tag:
                            summary = p_tag.get_text(strip=True)
                
                # Estimate published date (assume recent articles are in order)
                # More recent = higher in list
                hours_ago = idx * 2  # Rough estimate: 2 hours between articles
                published_date = datetime.now(timezone.utc) - timedelta(hours=hours_ago)
                
                # Generate ID
                article_id = generate_id_from_url(url, 'airundown')
                
                # Create article object
                article = {
                    'id': article_id,
                    'source': 'ai_rundown',
                    'title': title,
                    'url': url,
                    'published_date': published_date.isoformat(),
                    'summary': summary or 'No summary available.',
                    'author': 'Zach Mink, +4',  # Default author
                    'thumbnail': None,
                    'scraped_at': datetime.now(timezone.utc).isoformat()
                }
                
                processed.append(article)
                
            except Exception as e:
                print(f"⚠️  Error processing article {idx}: {e}")
                continue
        
        # Filter to last 24 hours (based on estimated dates)
        cutoff_time = datetime.now(timezone.utc) - timedelta(hours=24)
        articles = [
            a for a in processed 
            if datetime.fromisoformat(a['published_date']) >= cutoff_time
        ]
        
        print(f"✅ Processed {len(articles)} articles from last 24 hours")
        
        # Create result
        result = {
            'source': 'ai_rundown',
            'scraped_at': datetime.now(timezone.utc).isoformat(),
            'articles': articles
        }
        
        # Save to file
        save_result(result, 'airundown_raw.json')
        
        return result
        
    except requests.RequestException as e:
        print(f"❌ Network error: {e}")
        save_error(f"Network error: {e}", 'airundown_error.txt')
        return create_empty_result()
    except Exception as e:
        print(f"❌ Error scraping AI Rundown: {e}")
        save_error(str(e), 'airundown_error.txt')
        return create_empty_result()

def generate_id_from_url(url, prefix):
    """Generate unique ID from URL slug"""
    try:
        parts = url.rstrip('/').split('/')
        slug = parts[-1] if parts else 'unknown'
        return f"{prefix}_{slug}"
    except:
        return f"{prefix}_{hash(url)}"

def create_empty_result():
    """Create empty result structure"""
    return {
        'source': 'ai_rundown',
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
    result = scrape_airundown()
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
