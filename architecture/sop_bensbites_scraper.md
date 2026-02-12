# 📘 SOP: Ben's Bites Newsletter Scraper

**Version:** 1.0  
**Created:** 2026-02-10T00:54:00+07:00  
**Last Updated:** 2026-02-10T00:54:00+07:00

---

## 🎯 Goal

Scrape the latest articles from Ben's Bites newsletter (last 24 hours) and output structured JSON data conforming to the schema defined in `gemini.md`.

---

## 📥 Inputs

- **Source:** Ben's Bites RSS Feed (`https://www.bensbites.com/feed`)
- **Platform:** Substack
- **Time Window:** Last 24 hours from current time
- **No Authentication Required**

---

## 📤 Outputs

**File:** `.tmp/bensbites_raw.json`

**Schema:**
```json
{
  "source": "ben_bites",
  "scraped_at": "ISO 8601 timestamp",
  "articles": [
    {
      "id": "string (generated from URL slug)",
      "title": "string",
      "url": "string",
      "published_date": "ISO 8601 timestamp",
      "summary": "string (excerpt from content)",
      "author": "Ben Tossell",
      "thumbnail": "string (optional)",
      "scraped_at": "ISO 8601 timestamp"
    }
  ]
}
```

---

## ⚙️ Tool Logic

### Approach: RSS Feed Parsing
**Why RSS?** Ben's Bites is on Substack, which provides standard RSS feeds. This is more reliable and ethical than web scraping.

### Steps:
1. **Fetch RSS Feed**
   - URL: `https://www.bensbites.com/feed`
   - Use `feedparser` library (Python)
   - Headers:
     ```python
     {
       "User-Agent": "AI-News-Dashboard/1.0 (Educational Project)"
     }
     ```

2. **Parse RSS Entries**
   - Each entry contains:
     - `title`: Article title
     - `link`: Article URL
     - `published`: Publication date (RFC 2822 format)
     - `summary`: Article excerpt/description
     - `author`: Author name (Ben Tossell)

3. **Extract Article Data**
   - **Title:** `entry.title`
   - **URL:** `entry.link`
   - **Published Date:** Parse `entry.published` to ISO 8601
   - **Summary:** `entry.summary` (may contain HTML, strip tags)
   - **Author:** `entry.author` or default to "Ben Tossell"
   - **Thumbnail:** `entry.media_thumbnail` or `entry.enclosures` (if available)

4. **Generate Article IDs**
   - Extract slug from URL: `https://www.bensbites.com/p/{slug}` → `slug`
   - ID format: `bensbites_{slug}`

5. **Filter by Time Window**
   - Convert `published_date` to datetime
   - Filter entries where `published_date` is within last 24 hours
   - Use `datetime.now(timezone.utc) - timedelta(hours=24)` as cutoff

6. **Output JSON**
   - Write to `.tmp/bensbites_raw.json`
   - Include metadata: `source`, `scraped_at`, `articles` array

---

## 🚨 Edge Cases

### 1. No New Articles in Last 24 Hours
**Behavior:** Return empty `articles` array, but still include metadata
```json
{
  "source": "ben_bites",
  "scraped_at": "2026-02-10T00:54:00+07:00",
  "articles": []
}
```

### 2. RSS Feed Unavailable (Network Error)
**Behavior:**
- Log error to console
- Create error file: `.tmp/bensbites_error.txt` with timestamp and error message
- Exit with non-zero status code

### 3. Malformed RSS Feed
**Behavior:**
- If `feedparser` returns `bozo=1` (malformed XML), log warning
- Attempt to parse available entries
- If no entries parseable, treat as error (see #2)

### 4. Missing Fields in RSS Entry
**Behavior:**
- **Required fields** (title, link, published): Skip entry if missing, log warning
- **Optional fields** (summary, thumbnail): Use empty string or `null`
- **Author:** Default to "Ben Tossell" if missing

### 5. HTML in Summary Field
**Behavior:**
- Use `BeautifulSoup` to strip HTML tags: `BeautifulSoup(summary, "html.parser").get_text()`
- Truncate to 300 characters if too long
- Preserve line breaks as spaces

---

## 🔧 Dependencies

```bash
pip install feedparser beautifulsoup4 python-dateutil
```

---

## 🧪 Testing Checklist

- [ ] Fetches RSS feed successfully
- [ ] Parses all RSS entries
- [ ] Extracts all required fields (title, URL, published_date)
- [ ] Converts published_date to ISO 8601 format
- [ ] Filters articles to last 24 hours only
- [ ] Generates unique IDs from URL slugs
- [ ] Strips HTML from summary field
- [ ] Handles missing optional fields (thumbnail, summary)
- [ ] Handles network errors gracefully
- [ ] Handles malformed RSS gracefully
- [ ] Outputs valid JSON to `.tmp/bensbites_raw.json`
- [ ] JSON conforms to schema in `gemini.md`

---

## 📝 Maintenance Notes

- **RSS Feed Stability:** Substack RSS feeds are very stable. Low maintenance expected.
- **Performance:** RSS parsing is fast (~1-2 seconds). Much faster than web scraping.
- **Date Accuracy:** RSS provides precise publication timestamps. No estimation needed.
- **Future Enhancement:** Consider caching RSS feed for 1 hour to reduce requests if scraper runs frequently.
