"""
Run All Scrapers
Master script to scrape both sources and merge data
"""

import sys
from pathlib import Path

# Add tools directory to path
tools_dir = Path(__file__).parent
sys.path.insert(0, str(tools_dir))

from scrape_bensbites import scrape_bensbites
from scrape_airundown import scrape_airundown
from merge_and_filter import merge_and_filter

def main():
    """Run all scrapers in sequence"""
    print("=" * 60)
    print("🚀 AI News Dashboard - Data Collection")
    print("=" * 60)
    print()
    
    # Step 1: Scrape Ben's Bites
    print("📰 Step 1/3: Scraping Ben's Bites...")
    print("-" * 60)
    bensbites_result = scrape_bensbites()
    print()
    
    # Step 2: Scrape AI Rundown
    print("📰 Step 2/3: Scraping AI Rundown...")
    print("-" * 60)
    airundown_result = scrape_airundown()
    print()
    
    # Step 3: Merge and filter
    print("🔄 Step 3/3: Merging and filtering...")
    print("-" * 60)
    final_result = merge_and_filter()
    print()
    
    # Final summary
    print("=" * 60)
    print("✅ Data Collection Complete!")
    print("=" * 60)
    print(f"📊 Total articles collected: {final_result['total_count']}")
    print(f"🕐 Last updated: {final_result['last_updated']}")
    print()
    print("📁 Output file: .tmp/filtered_articles.json")
    print("🌐 Refresh your dashboard to see the latest articles!")
    print("=" * 60)

if __name__ == '__main__':
    main()
