# AI News Dashboard - Quick Start

## Running the Scrapers

To collect the latest AI news articles:

```bash
cd "G:/T.A.S.K AI/Antigravity/Scraper"
python tools/run_all.py
```

This will:
1. Scrape Ben's Bites (RSS feed)
2. Scrape AI Rundown (web scraping)
3. Merge and filter to last 24 hours
4. Save to `.tmp/filtered_articles.json`

## Viewing the Dashboard

**IMPORTANT:** Due to browser CORS restrictions, you must use a local web server:

### Option 1: Use the Batch Script (Easiest)
```bash
serve_dashboard.bat
```

Then open in browser:
```
http://localhost:8000/dashboard/index.html
```

### Option 2: Manual Server Start
```bash
cd "G:/T.A.S.K AI/Antigravity/Scraper"
python -m http.server 8000
```

Then open in browser:
```
http://localhost:8000/dashboard/index.html
```

**Note:** Double-clicking `index.html` will only show mock data due to browser security restrictions. Always use the web server to see real scraped data.

## Complete Workflow

1. **Get fresh data:**
   ```bash
   run_scrapers.bat
   ```

2. **Start dashboard server:**
   ```bash
   serve_dashboard.bat
   ```

3. **Open in browser:**
   ```
   http://localhost:8000/dashboard/index.html
   ```

4. **Stop server:** Press `Ctrl+C` in the terminal

## Individual Scrapers

Run scrapers separately if needed:

```bash
# Ben's Bites only
python tools/scrape_bensbites.py

# AI Rundown only
python tools/scrape_airundown.py

# Merge existing data
python tools/merge_and_filter.py
```

## Automation

To run automatically every 24 hours, set up a Windows Task Scheduler task:

1. Open Task Scheduler
2. Create Basic Task
3. Trigger: Daily at your preferred time
4. Action: Start a program
   - Program: `python`
   - Arguments: `tools/run_all.py`
   - Start in: `G:\T.A.S.K AI\Antigravity\Scraper`

## Files

- **Dashboard:** `dashboard/index.html`
- **Scrapers:** `tools/scrape_*.py`
- **Data:** `.tmp/filtered_articles.json`
- **Architecture:** `architecture/sop_*.md`
