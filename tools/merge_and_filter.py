"""
Merge and Filter Articles
Combines data from both scrapers and filters to last 24 hours
"""

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

def merge_and_filter():
    """
    Merge articles from both sources and filter to last 24 hours
    """
    print("🔄 Merging and filtering articles...")
    
    tmp_dir = Path(__file__).parent.parent / '.tmp'
    
    # Load Ben's Bites data
    bensbites_file = tmp_dir / 'bensbites_raw.json'
    bensbites_articles = []
    if bensbites_file.exists():
        try:
            with open(bensbites_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                bensbites_articles = data.get('articles', [])
            print(f"✅ Loaded {len(bensbites_articles)} articles from Ben's Bites")
        except Exception as e:
            print(f"⚠️  Error loading Ben's Bites data: {e}")
    else:
        print("⚠️  Ben's Bites data file not found")
    
    # Load AI Rundown data
    airundown_file = tmp_dir / 'airundown_raw.json'
    airundown_articles = []
    if airundown_file.exists():
        try:
            with open(airundown_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                airundown_articles = data.get('articles', [])
            print(f"✅ Loaded {len(airundown_articles)} articles from AI Rundown")
        except Exception as e:
            print(f"⚠️  Error loading AI Rundown data: {e}")
    else:
        print("⚠️  AI Rundown data file not found")
    
    # Merge articles
    all_articles = bensbites_articles + airundown_articles
    print(f"📊 Total articles before filtering: {len(all_articles)}")
    
    # Remove duplicates by ID
    seen_ids = set()
    unique_articles = []
    for article in all_articles:
        if article['id'] not in seen_ids:
            seen_ids.add(article['id'])
            unique_articles.append(article)
    
    print(f"✅ Removed {len(all_articles) - len(unique_articles)} duplicates")
    
    # Filter to last 24 hours
    cutoff_time = datetime.now(timezone.utc) - timedelta(hours=24)
    filtered_articles = []
    
    for article in unique_articles:
        try:
            published_date = datetime.fromisoformat(article['published_date'])
            if published_date >= cutoff_time:
                filtered_articles.append(article)
        except Exception as e:
            print(f"⚠️  Error parsing date for {article.get('id')}: {e}")
            continue
    
    print(f"✅ Filtered to {len(filtered_articles)} articles from last 24 hours")
    
    # Sort by published_date (newest first)
    filtered_articles.sort(
        key=lambda x: datetime.fromisoformat(x['published_date']),
        reverse=True
    )
    
    # Create result
    result = {
        'articles': filtered_articles,
        'last_updated': datetime.now(timezone.utc).isoformat(),
        'total_count': len(filtered_articles),
        'saved_count': 0  # Will be updated by frontend
    }
    
    # Save to file
    output_file = tmp_dir / 'filtered_articles.json'
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"💾 Saved merged data to: {output_file}")
    except Exception as e:
        print(f"❌ Error saving merged data: {e}")
    
    # Also copy to dashboard/data/ for Vercel deployment
    dashboard_data_dir = Path(__file__).parent.parent / 'dashboard' / 'data'
    dashboard_data_dir.mkdir(exist_ok=True)
    dashboard_file = dashboard_data_dir / 'articles.json'
    try:
        with open(dashboard_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"💾 Copied to dashboard: {dashboard_file}")
    except Exception as e:
        print(f"⚠️  Could not copy to dashboard: {e}")
    
    return result

if __name__ == '__main__':
    result = merge_and_filter()
    print(f"\n📊 Final Summary:")
    print(f"   Total articles: {result['total_count']}")
    print(f"   Last updated: {result['last_updated']}")
    
    if result['articles']:
        print(f"\n📰 Sources breakdown:")
        sources = {}
        for article in result['articles']:
            source = article['source']
            sources[source] = sources.get(source, 0) + 1
        
        for source, count in sources.items():
            print(f"   {source}: {count} articles")
