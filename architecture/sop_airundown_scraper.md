# 📘 SOP: AI Rundown Newsletter Scraper

**Version:** 1.0  
**Created:** 2026-02-10T00:54:00+07:00  
**Last Updated:** 2026-02-10T00:54:00+07:00

---

## 🎯 Goal

Scrape the latest articles from The Rundown AI newsletter (last 24 hours) and output structured JSON data conforming to the schema defined in `gemini.md`.

---

## 📥 Inputs

- **Source:** The Rundown AI Website (`https://www.therundown.ai`)
- **Target Section:** "Latest Articles" on homepage
- **Time Window:** Last 24 hours from current time
- **No Authentication Required**

---

## 📤 Outputs

**File:** `.tmp/airundown_raw.json`

**Schema:**
```json
{
  "source": "ai_rundown",
  "scraped_at": "ISO 8601 timestamp",
  "articles": [
    {
      "id": "string (generated from URL slug)",
      "title": "string",
      "url": "string",
      "published_date": "ISO 8601 timestamp (estimated if not available)",
      "summary": "string (subtitle/description)",
      "author": "string (e.g., 'Zach Mink, +4')",
      "thumbnail": "string (optional)",
      "scraped_at": "ISO 8601 timestamp"
    }
  ]
}
```

---

## ⚙️ Tool Logic

### Approach: Web Scraping (BeautifulSoup + Requests)
**Why Web Scraping?** No RSS feed available (404 error on `/feed`). Must parse HTML directly.

### Steps:
1. **Fetch Homepage**
   - URL: `https://www.therundown.ai`
   - Use `requests` library
   - Headers:
     ```python
     {
       "User-Agent": "AI-News-Dashboard/1.0 (Educational Project)",
       "Accept": "text/html,application/xhtml+xml"
     }
     ```

2. **Parse HTML**
   - Use BeautifulSoup (`html.parser`)
   - Locate "Latest Articles" section
   - Extract article cards/links

3. **Extract Article Data**
   - **Title:** H3 or article heading text
   - **URL:** `href` attribute (pattern: `https://www.therundown.ai/p/{slug}`)
   - **Summary:** Subtitle text (usually starts with "PLUS:")
   - **Author:** Author attribution text (e.g., "Zach Mink, +4")

4. **Estimate Publication Date**
   - **Challenge:** Homepage may not show exact timestamps
   - **Solution:** 
     - Check for relative time indicators ("2 hours ago", "yesterday")
     - If not available, assume articles are in chronological order
     - Assign estimated timestamps based on scrape time and position
     - **Alternative:** Visit individual article pages to get precise dates (slower)

5. **Generate Article IDs**
   - Extract slug from URL: `https://www.therundown.ai/p/{slug}` → `slug`
   - ID format: `airundown_{slug}`

6. **Filter by Time Window**
   - If precise dates available, filter to last 24 hours
   - If estimated, take top N articles (e.g., first 10) and assume they're recent

7. **Output JSON**
   - Write to `.tmp/airundown_raw.json`
   - Include metadata: `source`, `scraped_at`, `articles` array

---

## 🚨 Edge Cases

### 1. No New Articles in Last 24 Hours
**Behavior:** Return empty `articles` array, but still include metadata
```json
{
  "source": "ai_rundown",
  "scraped_at": "2026-02-10T00:54:00+07:00",
  "articles": []
}
```

### 2. Website Unavailable (Network Error)
**Behavior:**
- Log error to console
- Create error file: `.tmp/airundown_error.txt` with timestamp and error message
- Exit with non-zero status code

### 3. HTML Structure Changed
**Behavior:**
- If expected selectors not found, log warning
- Attempt fallback selectors (e.g., search for `<h3>` tags with article links)
- If fallback fails, treat as error (see #2)
- **Update SOP** with new selectors once identified

### 4. Rate Limiting / IP Blocking
**Behavior:**
- Implement 2-second delay before request
- If 429 status code received, wait 60 seconds and retry once
- If blocked (403), log error and exit
- **Future:** Rotate User-Agents or use proxy if persistent blocking occurs

### 5. Dynamic Content (JavaScript Rendering)
**Behavior:**
- If content is not in initial HTML, switch to Selenium approach
- **Update SOP** to use Selenium + headless Chrome
- Extract `page_source` after waiting for content to load
- Pass to BeautifulSoup for parsing

---

## 🔧 Dependencies

```bash
pip install requests beautifulsoup4 python-dateutil
# If dynamic content detected:
pip install selenium webdriver-manager
```

---

## 🧪 Testing Checklist

- [ ] Fetches homepage successfully
- [ ] Locates "Latest Articles" section
- [ ] Extracts all required fields (title, URL, summary, author)
- [ ] Generates unique IDs from URL slugs
- [ ] Handles missing optional fields (thumbnail, precise dates)
- [ ] Handles network errors gracefully
- [ ] Handles HTML structure changes gracefully
- [ ] Outputs valid JSON to `.tmp/airundown_raw.json`
- [ ] JSON conforms to schema in `gemini.md`

---

## 📝 Maintenance Notes

- **HTML Selectors:** These may break if website redesigns. Monitor and update.
- **Date Extraction:** Current approach uses estimation. Consider visiting individual article pages for precise dates if needed.
- **Performance:** Web scraping is slower than RSS (~3-5 seconds). Acceptable for now.
- **Future Enhancement:** Check if AI Rundown offers an API or newsletter archive page.
