# 🔍 Findings & Research Log

**Project:** Antigravity Scraper  
**Created:** 2026-02-10T00:03:09+07:00  
**Last Updated:** 2026-02-10T00:54:00+07:00

---

## 📚 Research Notes

### 2026-02-10T00:03:09+07:00 - Project Initialization
- Empty workspace detected at `G:/T.A.S.K AI/Antigravity/Scraper`
- B.L.A.S.T. protocol activated
- A.N.T. 3-layer architecture will be implemented
- Protocol 0 initialization in progress

### 2026-02-10T00:54:00+07:00 - Phase 1 Research: Newsletter Sources

#### Ben's Bites Analysis
**Website:** https://www.bensbites.com  
**Platform:** Substack  
**Archive URL:** https://www.bensbites.com/archive

**Key Findings:**
- Hosted on Substack platform (bensbites.com domain)
- Archive page lists all newsletters chronologically by month/year
- Recent articles (Feb 2026) include:
  - "Vibe coding is old now"
  - "You don't need to be an engineer to build things"
  - "What's next for coding agents?"
- Each article has:
  - Title
  - Subtitle/description
  - URL pattern: `https://www.bensbites.com/p/{slug}`
  - Author: Ben Tossell
- Archive structure: Organized by month (e.g., "January 2026", "December 2025")
- **Scraping Approach:** Static HTML - can use BeautifulSoup + requests
- **Data Available:** Title, subtitle, URL, publication date (inferred from archive grouping)

#### AI Rundown (The Rundown AI) Analysis
**Website:** https://www.therundown.ai  
**Archive URL:** https://www.therundown.ai (Latest Articles section)

**Key Findings:**
- Custom website (not Substack)
- "Latest Articles" section on homepage displays recent content
- Recent articles (Feb 2026) include:
  - "AI ads steal the show at Super Bowl LX"
  - "OpenAI, Anthropic fight on the frontier"
  - "Anthropic's ad-free campaign takes aim at OpenAI"
  - "Sam Altman's OpenAI succession plan"
- Each article has:
  - Title
  - Subtitle (e.g., "PLUS: Build custom lead widgets...")
  - URL pattern: `https://www.therundown.ai/p/{slug}`
  - Author: Zach Mink, +4 (multiple authors)
- **Scraping Approach:** May require Selenium if content loads dynamically
- **Data Available:** Title, subtitle, URL, author

#### Reddit Integration (Future Phase)
**Status:** Deferred to later phase  
**Options:**
1. Reddit API (requires credentials: `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`)
2. Web scraping (less reliable, may violate ToS)
**Recommendation:** Use official Reddit API for reliability and compliance

---

## 🧩 Discoveries

### Scraping Best Practices (Python)
**Research Source:** Web search on scraping newsletter websites

**Key Learnings:**
1. **BeautifulSoup for Static Content:**
   - Ideal for parsing static HTML (Ben's Bites archive)
   - Pair with `requests` library
   - Use robust selectors: `find()`, `find_all()`, CSS selectors
   - Implement error handling with try-except blocks

2. **Selenium for Dynamic Content:**
   - Required for JavaScript-rendered content (potentially AI Rundown)
   - Use explicit waits (`WebDriverWait`) instead of `time.sleep()`
   - Run in headless mode for performance
   - Can extract `page_source` and pass to BeautifulSoup for parsing

3. **Combined Approach (Recommended):**
   - Use Selenium to navigate and wait for content to load
   - Extract `page_source` from Selenium
   - Parse with BeautifulSoup for efficient data extraction

4. **Ethical Considerations:**
   - Check `robots.txt` before scraping
   - Implement rate limiting (delays between requests)
   - Use descriptive User-Agent headers
   - Respect data privacy (no PII)
   - Scrape only necessary data

---

## ⚠️ Constraints & Limitations

### Technical Constraints
1. **24-Hour Window:** Must filter articles by publication date (last 24 hours only)
2. **Date Extraction Challenge:** 
   - Ben's Bites archive groups by month, not exact dates
   - May need to visit individual article pages to get precise timestamps
   - Alternative: Use RSS feeds if available
3. **Dynamic Content:** AI Rundown may use JavaScript rendering
4. **Rate Limiting:** Must implement delays to avoid IP blocking
5. **No APIs Available:** Both sources require web scraping (no official APIs)

### Data Quality
1. **Inconsistent Metadata:** Different sources have different data structures
2. **No Thumbnails:** May not be available on archive pages
3. **Author Attribution:** Ben's Bites = single author, AI Rundown = multiple authors

---

## 💡 Insights

### Architecture Recommendations
1. **Modular Scrapers:** Create separate scraper scripts for each source
   - `tools/scrape_bensbites.py`
   - `tools/scrape_airundown.py`
   - `tools/scrape_reddit.py` (future)

2. **Unified Data Format:** All scrapers should output to the same JSON schema (defined in `gemini.md`)

3. **Caching Strategy:** Store scraped data in `.tmp/` as JSON files
   - `.tmp/bensbites_raw.json`
   - `.tmp/airundown_raw.json`
   - Merge and deduplicate before display

4. **Date Filtering:** Implement post-scraping filter to keep only last 24 hours

5. **Error Recovery:** Each scraper should handle failures gracefully and log errors

### UI/UX Insights
1. **Source Badges:** Visually distinguish articles by source (Ben's Bites vs AI Rundown)
2. **Timestamp Display:** Show "X hours ago" for recency
3. **Save Functionality:** Use localStorage initially, migrate to Supabase in Phase 2
4. **Skeleton Loading:** Show loading states while scraping

---

## 🔗 Resources

### Documentation
- [BeautifulSoup Documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Selenium Python Documentation](https://selenium-python.readthedocs.io/)
- [Requests Library](https://docs.python-requests.org/)

### Target Websites
- Ben's Bites: https://www.bensbites.com/archive
- AI Rundown: https://www.therundown.ai

### Potential RSS Feeds (To Investigate)
- Ben's Bites RSS: https://www.bensbites.com/feed (Substack standard)
- AI Rundown RSS: https://www.therundown.ai/feed (to be verified)

**Note:** RSS feeds may provide easier access to publication dates and metadata!
