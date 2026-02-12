# 📋 Blueprint Summary - AI News Dashboard

**Project:** Antigravity Scraper  
**Created:** 2026-02-10T01:15:00+07:00  
**Status:** Phase 1 Complete ✅ | Phase 2 Ready to Begin

---

## 🎯 Project Vision

Build a **gorgeous, interactive AI news dashboard** that aggregates articles from:
- **Ben's Bites** (AI newsletter by Ben Tossell)
- **AI Rundown** (Daily AI news by The Rundown AI)
- **Reddit** (Future phase)

**Key Features:**
- Display only articles from last 24 hours
- Save articles for persistent viewing (localStorage → Supabase later)
- Beautiful UI following brand guidelines (Inter font, #152147 primary, #2A6DF4 accent)
- Runs every 24 hours, updates only when new content available

---

## 🏗️ Architecture Overview (A.N.T. 3-Layer System)

### Layer 1: Architecture (`architecture/`)
**Purpose:** Technical SOPs (Standard Operating Procedures)  
**Files Created:**
- `sop_bensbites_scraper.md` - RSS feed parsing approach
- `sop_airundown_scraper.md` - Web scraping approach

**What's Documented:**
- Goals, inputs, outputs for each scraper
- Step-by-step tool logic
- Edge case handling (network errors, missing data, HTML changes)
- Testing checklists
- Maintenance notes

### Layer 2: Navigation (Decision Making)
**Purpose:** System Pilot (you, the AI) routes data between SOPs and Tools  
**Status:** Active during execution

### Layer 3: Tools (`tools/`)
**Purpose:** Deterministic Python scripts  
**Status:** Ready for Phase 2 (Link) and Phase 3 (Architect)  
**Planned Scripts:**
- `scrape_bensbites.py` - RSS feed parser
- `scrape_airundown.py` - Web scraper
- `merge_data.py` - Combine and deduplicate articles
- `filter_24h.py` - Filter to last 24 hours only

---

## 📊 Data Flow

```
1. SCRAPE
   ├─ Ben's Bites RSS → .tmp/bensbites_raw.json
   └─ AI Rundown Web → .tmp/airundown_raw.json

2. MERGE
   └─ Combine → .tmp/merged_articles.json

3. FILTER
   └─ Last 24h → .tmp/filtered_articles.json

4. DISPLAY
   └─ Dashboard UI (HTML/CSS/JS)
      ├─ Load from .tmp/filtered_articles.json
      ├─ Save functionality (localStorage)
      └─ Future: Sync with Supabase
```

---

## 🔍 Key Research Findings

### Ben's Bites
- **Platform:** Substack
- **Scraping Method:** ✅ RSS Feed (`https://www.bensbites.com/feed`)
- **Advantages:** Fast, reliable, precise timestamps
- **Data Available:** Title, URL, published date, summary, author
- **Performance:** ~1-2 seconds

### AI Rundown
- **Platform:** Custom website
- **Scraping Method:** ⚠️ Web Scraping (no RSS available)
- **Challenges:** HTML structure may change, no precise timestamps on homepage
- **Data Available:** Title, URL, summary, author
- **Performance:** ~3-5 seconds
- **Fallback:** May need Selenium if content is JavaScript-rendered

---

## 🚨 Critical Decisions Made

1. **RSS vs Web Scraping:**
   - Ben's Bites: Use RSS (faster, more reliable)
   - AI Rundown: Use web scraping (only option)

2. **Date Filtering:**
   - Ben's Bites: Precise timestamps from RSS
   - AI Rundown: Estimate from article position or visit individual pages

3. **Error Handling:**
   - All scrapers write error logs to `.tmp/{source}_error.txt`
   - Graceful degradation: If one source fails, others continue

4. **Data Storage:**
   - Phase 1: `.tmp/` JSON files (local, ephemeral)
   - Phase 2: Supabase (cloud, persistent)

5. **UI Framework:**
   - Start with vanilla HTML/CSS/JS
   - Follow brand guidelines strictly
   - Use Inter font, defined color palette
   - Implement glassmorphism, micro-animations

---

## ✅ Phase 1 Deliverables (COMPLETE)

- [x] `gemini.md` - Project Constitution with schemas, rules, design system
- [x] `task_plan.md` - B.L.A.S.T. phase tracking
- [x] `findings.md` - 150+ lines of research documentation
- [x] `progress.md` - Execution log with errors, tests, results
- [x] `architecture/sop_bensbites_scraper.md` - RSS scraper SOP
- [x] `architecture/sop_airundown_scraper.md` - Web scraper SOP
- [x] Directory structure: `architecture/`, `tools/`, `.tmp/`

---

## 🎯 Next Steps (Phase 2: Link)

1. **Create `.env` file** (empty for now, no API keys needed yet)
2. **Install Python dependencies:**
   ```bash
   pip install feedparser beautifulsoup4 requests python-dateutil selenium webdriver-manager
   ```
3. **Create handshake scripts** in `tools/`:
   - `test_bensbites_connection.py` - Verify RSS feed access
   - `test_airundown_connection.py` - Verify homepage access
4. **Run connectivity tests** to ensure all sources are reachable
5. **Proceed to Phase 3: Architect** (build full scrapers)

---

## 📐 Design System (Brand Guidelines)

### Colors
- **Primary:** `#152147` (Deep Navy)
- **Accent:** `#2A6DF4` (Vibrant Blue)
- **Background:** `#F5F7F9` (Light Gray)
- **Text Primary:** `#0F1529` (Almost Black)
- **Link:** `#0F1529`

### Typography
- **Font:** Inter (Google Fonts)
- **H1:** 72px
- **H2:** 48px
- **Body:** 20px

### Design Principles
- Modern, clean aesthetic
- Glassmorphism effects
- Smooth micro-animations
- Card-based layout for articles
- Responsive grid system
- Premium feel, not MVP

---

## 🛡️ Risk Mitigation

| Risk | Mitigation |
|------|-----------|
| AI Rundown changes HTML structure | Monitor regularly, update selectors in SOP, implement fallback selectors |
| Network errors during scraping | Retry logic, error logging, graceful degradation |
| No articles in last 24 hours | Return empty array, don't crash, show "No new articles" in UI |
| Rate limiting / IP blocking | Implement delays (2 seconds), descriptive User-Agent, respect robots.txt |
| RSS feed becomes unavailable | Fallback to web scraping Ben's Bites archive page |

---

## 📝 Maintenance Philosophy

**"Update the SOP before updating the code."**

When errors occur or requirements change:
1. Analyze the root cause
2. Update the relevant SOP in `architecture/`
3. Then update the code in `tools/`
4. Log the change in `progress.md`
5. Update `gemini.md` if schemas or rules change

This ensures the system is **self-documenting** and **self-healing**.

---

## 🚀 Success Criteria

**Phase 1 (Blueprint):** ✅ COMPLETE
- Research documented
- Architecture SOPs created
- Blueprint approved

**Phase 2 (Link):** 🔄 NEXT
- All external services verified
- Handshake scripts working

**Phase 3 (Architect):** 🔜 PENDING
- Scrapers built and tested
- Data merging working
- 24-hour filtering working

**Phase 4 (Stylize):** 🔜 PENDING
- Dashboard UI built
- Brand guidelines applied
- Save functionality working

**Phase 5 (Trigger):** 🔜 PENDING
- 24-hour automation configured
- System deployed and monitored

---

**Blueprint Status:** ✅ **APPROVED AND COMPLETE**  
**Ready to proceed to Phase 2: Link**
