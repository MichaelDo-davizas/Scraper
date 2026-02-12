# 📜 Project Constitution (gemini.md)

**Last Updated:** 2026-02-10T00:54:00+07:00

---

## 🎯 Project Identity

**Project Name:** AI News Dashboard  
**Status:** Protocol 0 Complete - Moving to Phase 1 (Blueprint)  
**Current Phase:** Phase 1: Blueprint - Data Schema Definition

### North Star 🌟
Build a **beautiful, interactive dashboard** that aggregates and displays the latest AI news articles from multiple sources (Ben's Bites, AI Rundown, Reddit) from the last 24 hours, with the ability to save articles for persistent viewing.

---

## 📊 Data Schemas

### Input Schema (Raw Scraped Data)
```json
{
  "source": "string (ben_bites | ai_rundown | reddit)",
  "articles": [
    {
      "id": "string (unique identifier)",
      "title": "string",
      "url": "string",
      "published_date": "ISO 8601 timestamp",
      "summary": "string (optional)",
      "author": "string (optional)",
      "thumbnail": "string (URL, optional)",
      "upvotes": "number (Reddit only, optional)",
      "comments": "number (Reddit only, optional)",
      "scraped_at": "ISO 8601 timestamp"
    }
  ]
}
```

### Output Schema (Payload - Dashboard Display)
```json
{
  "articles": [
    {
      "id": "string",
      "source": "string",
      "title": "string",
      "url": "string",
      "published_date": "ISO 8601 timestamp",
      "summary": "string",
      "author": "string",
      "thumbnail": "string",
      "is_saved": "boolean",
      "metadata": {
        "upvotes": "number (optional)",
        "comments": "number (optional)"
      }
    }
  ],
  "last_updated": "ISO 8601 timestamp",
  "total_count": "number",
  "saved_count": "number"
}
```

### Database Schema (Supabase - Future Phase)
```sql
-- Table: articles
CREATE TABLE articles (
  id TEXT PRIMARY KEY,
  source TEXT NOT NULL,
  title TEXT NOT NULL,
  url TEXT NOT NULL,
  published_date TIMESTAMP NOT NULL,
  summary TEXT,
  author TEXT,
  thumbnail TEXT,
  upvotes INTEGER,
  comments INTEGER,
  is_saved BOOLEAN DEFAULT FALSE,
  scraped_at TIMESTAMP DEFAULT NOW(),
  created_at TIMESTAMP DEFAULT NOW()
);

-- Index for performance
CREATE INDEX idx_published_date ON articles(published_date DESC);
CREATE INDEX idx_is_saved ON articles(is_saved);
CREATE INDEX idx_source ON articles(source);
```

---

## ⚖️ Behavioral Rules

### Core Principles
1. **Data-First Rule:** No coding begins until schemas are defined ✅
2. **Self-Annealing:** All errors must update architecture documentation
3. **Deterministic Logic:** Business logic lives in tools, not in LLM reasoning

### Project-Specific Rules
1. **24-Hour Window:** Only display articles from the last 24 hours
2. **New Data Only:** If no new articles exist, don't update the display
3. **Persistence:** Saved articles must persist across page refreshes
4. **Non-Destructive:** Never delete existing data, only append new articles
5. **Gorgeous UI:** Follow brand guidelines strictly (see Design System below)
6. **Interactive:** Smooth animations, hover effects, responsive design
7. **Performance:** Fast load times, optimized rendering

---

## 🎨 Design System (Brand Guidelines)

### Color Palette
- **Primary:** `#152147` (Deep Navy)
- **Accent:** `#2A6DF4` (Vibrant Blue)
- **Background:** `#F5F7F9` (Light Gray)
- **Text Primary:** `#0F1529` (Almost Black)
- **Link:** `#0F1529` (Matches Text Primary)

### Typography
- **Font Family:** Inter (Google Fonts)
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

## 🏗️ Architectural Invariants

### Layer 1: Architecture (`architecture/`)
- Technical SOPs in Markdown
- Updated BEFORE code changes

### Layer 2: Navigation (Decision Making)
- System Pilot reasoning layer
- Routes data between SOPs and Tools

### Layer 3: Tools (`tools/`)
- Deterministic Python scripts
- Atomic and testable
- Use `.tmp/` for intermediates

---

## 🔐 Integration Points

### External Services (Phase 1 - Initial)
1. **Ben's Bites Newsletter** - Web scraping (no API)
2. **AI Rundown Newsletter** - Web scraping (no API)
3. **Reddit** - Web scraping or Reddit API (to be determined)

### External Services (Phase 2 - Future)
4. **Supabase** - Database for persistence (credentials needed later)

### Environment Variables
```bash
# Phase 1 (Current)
# No API keys needed for initial web scraping

# Phase 2 (Future)
SUPABASE_URL=
SUPABASE_KEY=
REDDIT_CLIENT_ID=
REDDIT_CLIENT_SECRET=
```

---

## 📝 Maintenance Log

### 2026-02-10T00:54:00+07:00
- Discovery Questions answered ✅
- Data schemas defined (Input, Output, Database) ✅
- Behavioral rules documented ✅
- Design system integrated from brand guidelines ✅
- Integration points identified ✅
- **Protocol 0 COMPLETE** ✅
- Ready to proceed to Phase 1: Blueprint (Research & Planning)
