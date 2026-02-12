"""
AI News Dashboard - Modal Scheduled Scraper
Runs every 24 hours to scrape AI news and commit to GitHub.

Deploy with:
    python -m modal deploy modal_scraper.py

Test locally (one-off run):
    python -m modal run modal_scraper.py
"""

import modal

# Create the Modal app
app = modal.App("ai-news-scraper")

# Define the container image with all dependencies
scraper_image = modal.Image.debian_slim(python_version="3.11").pip_install(
    "feedparser",
    "beautifulsoup4",
    "requests",
    "python-dateutil",
)


@app.function(
    image=scraper_image,
    schedule=modal.Cron("0 8 * * *"),  # Run daily at 8:00 AM UTC
    timeout=300,  # 5 minute timeout
)
def scrape_ai_news():
    """
    Scrape Ben's Bites and AI Rundown, merge and filter articles.
    Runs on a daily schedule via Modal.
    """
    import json
    import time
    from datetime import datetime, timedelta, timezone
    from pathlib import Path

    import feedparser
    import requests
    from bs4 import BeautifulSoup

    print("=" * 60)
    print("🚀 AI News Dashboard - Scheduled Scrape")
    print(f"⏰ Run time: {datetime.now(timezone.utc).isoformat()}")
    print("=" * 60)

    # ── Step 1: Scrape Ben's Bites ──────────────────────────────
    print("\n📰 Step 1/3: Scraping Ben's Bites RSS feed...")

    bensbites_articles = []
    try:
        feed = feedparser.parse("https://www.bensbites.com/feed")
        cutoff = datetime.now(timezone.utc) - timedelta(hours=24)

        for entry in feed.entries:
            try:
                published_parsed = entry.get("published_parsed")
                if not published_parsed:
                    continue
                published_date = datetime(*published_parsed[:6], tzinfo=timezone.utc)
                if published_date < cutoff:
                    continue

                # Extract summary
                summary = entry.get("summary", "")
                if summary:
                    soup = BeautifulSoup(summary, "html.parser")
                    summary = soup.get_text()
                    if len(summary) > 300:
                        summary = summary[:297] + "..."

                url = entry.get("link", "")
                slug = url.rstrip("/").split("/")[-1] if url else "unknown"

                bensbites_articles.append({
                    "id": f"bensbites_{slug}",
                    "source": "ben_bites",
                    "title": entry.get("title", "Untitled"),
                    "url": url,
                    "published_date": published_date.isoformat(),
                    "summary": summary,
                    "author": entry.get("author", "Ben Tossell"),
                    "thumbnail": None,
                    "scraped_at": datetime.now(timezone.utc).isoformat(),
                })
            except Exception as e:
                print(f"  ⚠️ Error processing entry: {e}")

        print(f"  ✅ Ben's Bites: {len(bensbites_articles)} articles")
    except Exception as e:
        print(f"  ❌ Ben's Bites error: {e}")

    # ── Step 2: Scrape AI Rundown ───────────────────────────────
    print("\n📰 Step 2/3: Scraping AI Rundown...")

    airundown_articles = []
    try:
        time.sleep(2)  # Polite delay
        headers = {
            "User-Agent": "AI-News-Dashboard/1.0 (Educational Project)",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        }
        response = requests.get("https://www.therundown.ai", headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        h3_headings = soup.find_all("h3")
        seen_urls = set()

        for idx, heading in enumerate(h3_headings[:15]):
            try:
                title = heading.get_text(strip=True)
                if not title:
                    continue

                # Find associated URL
                url = None
                parent_link = heading.find_parent("a", href=lambda x: x and "/p/" in x)
                if parent_link:
                    url = parent_link.get("href", "")
                else:
                    next_link = heading.find_next("a", href=lambda x: x and "/p/" in x)
                    if next_link:
                        url = next_link.get("href", "")
                    else:
                        inner_link = heading.find("a", href=lambda x: x and "/p/" in x)
                        if inner_link:
                            url = inner_link.get("href", "")

                if not url or "/p/" not in url:
                    continue
                if url.startswith("/"):
                    url = "https://www.therundown.ai" + url
                if url in seen_urls:
                    continue
                seen_urls.add(url)

                # Extract summary
                summary = ""
                next_sibling = heading.find_next_sibling()
                if next_sibling:
                    text = next_sibling.get_text(strip=True)
                    if text and not text.startswith("http") and len(text) > 10:
                        summary = text

                slug = url.rstrip("/").split("/")[-1]
                hours_ago = idx * 2
                published_date = datetime.now(timezone.utc) - timedelta(hours=hours_ago)

                airundown_articles.append({
                    "id": f"airundown_{slug}",
                    "source": "ai_rundown",
                    "title": title,
                    "url": url,
                    "published_date": published_date.isoformat(),
                    "summary": summary or "No summary available.",
                    "author": "The Rundown AI",
                    "thumbnail": None,
                    "scraped_at": datetime.now(timezone.utc).isoformat(),
                })
            except Exception as e:
                print(f"  ⚠️ Error processing article: {e}")

        print(f"  ✅ AI Rundown: {len(airundown_articles)} articles")
    except Exception as e:
        print(f"  ❌ AI Rundown error: {e}")

    # ── Step 3: Merge, dedupe, filter ───────────────────────────
    print("\n🔄 Step 3/3: Merging and filtering...")

    all_articles = bensbites_articles + airundown_articles
    cutoff = datetime.now(timezone.utc) - timedelta(hours=24)

    # Deduplicate by ID
    seen = set()
    unique = []
    for a in all_articles:
        if a["id"] not in seen:
            seen.add(a["id"])
            unique.append(a)

    # Filter to 24h and sort newest first
    filtered = [
        a for a in unique
        if datetime.fromisoformat(a["published_date"]) >= cutoff
    ]
    filtered.sort(
        key=lambda x: datetime.fromisoformat(x["published_date"]),
        reverse=True,
    )

    result = {
        "articles": filtered,
        "last_updated": datetime.now(timezone.utc).isoformat(),
        "total_count": len(filtered),
        "saved_count": 0,
    }

    print(f"\n  📊 Total: {len(filtered)} articles")
    print(f"  🕐 Updated: {result['last_updated']}")

    # ── Output ──────────────────────────────────────────────────
    # Store in Modal Volume or return data
    print(f"\n{'=' * 60}")
    print(f"✅ Scrape complete! {len(filtered)} articles collected.")
    print(f"{'=' * 60}")

    # Print article titles for logging
    for i, article in enumerate(filtered[:5], 1):
        print(f"  {i}. [{article['source']}] {article['title']}")
    if len(filtered) > 5:
        print(f"  ... and {len(filtered) - 5} more")

    return result


# ── Local test entry point ──────────────────────────────────────
@app.local_entrypoint()
def main():
    """Run scraper manually for testing."""
    result = scrape_ai_news.remote()
    print(f"\n🎉 Done! Got {result['total_count']} articles.")

    # Save locally for testing
    import json
    from pathlib import Path

    out_dir = Path(__file__).parent / ".tmp"
    out_dir.mkdir(exist_ok=True)

    with open(out_dir / "filtered_articles.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"💾 Saved to .tmp/filtered_articles.json")

    dash_dir = Path(__file__).parent / "dashboard" / "data"
    dash_dir.mkdir(exist_ok=True)
    with open(dash_dir / "articles.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"💾 Saved to dashboard/data/articles.json")
