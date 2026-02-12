// ==========================================
// AI News Dashboard - JavaScript
// ==========================================

// State Management
let allArticles = [];
let savedArticles = new Set();
let currentFilters = {
    source: 'all',
    timeRange: 24
};

// Initialize Dashboard
document.addEventListener('DOMContentLoaded', () => {
    loadSavedArticles();
    loadArticles();
});

// Load Saved Articles from localStorage
function loadSavedArticles() {
    const saved = localStorage.getItem('savedArticles');
    if (saved) {
        savedArticles = new Set(JSON.parse(saved));
    }
}

// Save Articles to localStorage
function saveSavedArticles() {
    localStorage.setItem('savedArticles', JSON.stringify([...savedArticles]));
}

// Load Articles from JSON
async function loadArticles() {
    try {
        let data = null;

        // Try multiple data sources in order of priority:
        // 1. data/articles.json (Vercel / production)
        // 2. ../.tmp/filtered_articles.json (local development with server)
        const dataPaths = [
            'data/articles.json',
            '../.tmp/filtered_articles.json'
        ];

        for (const path of dataPaths) {
            try {
                const response = await fetch(path);
                if (response.ok) {
                    data = await response.json();
                    console.log(`Loaded data from: ${path}`);
                    break;
                }
            } catch (e) {
                // Try next path
            }
        }

        if (data && data.articles && data.articles.length > 0) {
            allArticles = data.articles;
        } else {
            // Use mock data as fallback
            console.log('Using mock data for demonstration');
            allArticles = getMockArticles();
        }

        renderArticles();
        updateMetrics();
        updateLastUpdated();
    } catch (error) {
        console.error('Error loading articles:', error);
        allArticles = getMockArticles();
        renderArticles();
        updateMetrics();
        updateLastUpdated();
    }
}

// Get Mock Articles for Demo
function getMockArticles() {
    const now = new Date();
    return [
        {
            id: 'bensbites_1',
            source: 'ben_bites',
            title: 'Vibe coding is old now',
            url: 'https://www.bensbites.com/p/vibe-coding-is-old-now',
            published_date: new Date(now - 2 * 60 * 60 * 1000).toISOString(),
            summary: 'Karpathy on one year of vibe-coding and a need for a better name. He suggests agentic engineering—I prefer it because there\'s less of a negative connotation.',
            author: 'Ben Tossell'
        },
        {
            id: 'airundown_1',
            source: 'ai_rundown',
            title: 'OpenAI, Anthropic fight on the frontier',
            url: 'https://www.therundown.ai/p/openai-anthropic-fight-on-the-frontier',
            published_date: new Date(now - 4 * 60 * 60 * 1000).toISOString(),
            summary: 'PLUS: Cut down reporting times with Claude in Excel. The latest developments in AI model competition.',
            author: 'Zach Mink, +4'
        },
        {
            id: 'bensbites_2',
            source: 'ben_bites',
            title: 'What\'s next for coding agents?',
            url: 'https://www.bensbites.com/p/whats-next-for-coding-agents',
            published_date: new Date(now - 6 * 60 * 60 * 1000).toISOString(),
            summary: 'New UIs, lobsters and imagined worlds. Exploring the future of AI-powered development tools.',
            author: 'Ben Tossell'
        },
        {
            id: 'airundown_2',
            source: 'ai_rundown',
            title: 'AI ads steal the show at Super Bowl LX',
            url: 'https://www.therundown.ai/p/ai-ads-super-bowl',
            published_date: new Date(now - 8 * 60 * 60 * 1000).toISOString(),
            summary: 'PLUS: Build custom lead widgets for your site without coding. AI takes center stage in advertising.',
            author: 'Zach Mink, +4'
        },
        {
            id: 'bensbites_3',
            source: 'ben_bites',
            title: 'You don\'t need to be an engineer to build things',
            url: 'https://www.bensbites.com/p/you-dont-need-to-be-an-engineer-to',
            published_date: new Date(now - 10 * 60 * 60 * 1000).toISOString(),
            summary: 'Why should they have all the fun? Building with AI agents is becoming accessible to everyone.',
            author: 'Ben Tossell'
        },
        {
            id: 'airundown_3',
            source: 'ai_rundown',
            title: 'Sam Altman\'s OpenAI succession plan',
            url: 'https://www.therundown.ai/p/sam-altmans-openai-succession-plan',
            published_date: new Date(now - 12 * 60 * 60 * 1000).toISOString(),
            summary: 'PLUS: Build a "brand twin" that writes in your exact voice. Leadership changes at OpenAI.',
            author: 'Zach Mink, +4'
        }
    ];
}

// Render Articles
function renderArticles() {
    const grid = document.getElementById('articlesGrid');
    const emptyState = document.getElementById('emptyState');

    // Filter articles
    const filtered = filterArticles();

    if (filtered.length === 0) {
        grid.style.display = 'none';
        emptyState.style.display = 'block';
        return;
    }

    grid.style.display = 'grid';
    emptyState.style.display = 'none';

    grid.innerHTML = filtered.map(article => createArticleCard(article)).join('');
}

// Filter Articles
function filterArticles() {
    let filtered = [...allArticles];

    // Filter by source
    if (currentFilters.source !== 'all') {
        filtered = filtered.filter(article => article.source === currentFilters.source);
    }

    // Filter by time range
    const now = new Date();
    const cutoff = new Date(now - currentFilters.timeRange * 60 * 60 * 1000);
    filtered = filtered.filter(article => new Date(article.published_date) >= cutoff);

    return filtered;
}

// Create Article Card HTML
function createArticleCard(article) {
    const isSaved = savedArticles.has(article.id);
    const sourceClass = article.source === 'ben_bites' ? 'ben-bites' : 'ai-rundown';
    const sourceName = article.source === 'ben_bites' ? 'Ben\'s Bites' : 'AI Rundown';
    const timeAgo = formatTimeAgo(article.published_date);

    return `
        <div class="article-card" data-id="${article.id}">
            <div class="article-header">
                <span class="source-badge ${sourceClass}">${sourceName}</span>
                <span class="article-time">${timeAgo}</span>
            </div>
            <h3 class="article-title">${article.title}</h3>
            <p class="article-summary">${article.summary || 'No summary available.'}</p>
            <div class="article-footer">
                <a href="${article.url}" target="_blank" rel="noopener noreferrer" class="read-more">
                    Read More
                    <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                        <path d="M6 12L10 8L6 4" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                    </svg>
                </a>
                <button class="save-btn ${isSaved ? 'saved' : ''}" onclick="toggleSave('${article.id}', event)">
                    <svg viewBox="0 0 24 24" fill="${isSaved ? 'currentColor' : 'none'}" stroke="currentColor" stroke-width="2">
                        <path d="M20.84 4.61C20.3292 4.099 19.7228 3.69364 19.0554 3.41708C18.3879 3.14052 17.6725 2.99817 16.95 2.99817C16.2275 2.99817 15.5121 3.14052 14.8446 3.41708C14.1772 3.69364 13.5708 4.099 13.06 4.61L12 5.67L10.94 4.61C9.9083 3.57831 8.50903 2.99871 7.05 2.99871C5.59096 2.99871 4.19169 3.57831 3.16 4.61C2.1283 5.64169 1.54871 7.04097 1.54871 8.5C1.54871 9.95903 2.1283 11.3583 3.16 12.39L4.22 13.45L12 21.23L19.78 13.45L20.84 12.39C21.351 11.8792 21.7564 11.2728 22.0329 10.6054C22.3095 9.93789 22.4518 9.22248 22.4518 8.5C22.4518 7.77752 22.3095 7.06211 22.0329 6.39464C21.7564 5.72718 21.351 5.12084 20.84 4.61V4.61Z" stroke-linecap="round" stroke-linejoin="round"/>
                    </svg>
                </button>
            </div>
        </div>
    `;
}

// Toggle Save Article
function toggleSave(articleId, event) {
    event.stopPropagation();

    if (savedArticles.has(articleId)) {
        savedArticles.delete(articleId);
    } else {
        savedArticles.add(articleId);
    }

    saveSavedArticles();
    renderArticles();
    updateMetrics();

    // Add pulse animation
    const btn = event.currentTarget;
    btn.style.animation = 'none';
    setTimeout(() => {
        btn.style.animation = 'pulse 0.3s ease';
    }, 10);
}

// Format Time Ago
function formatTimeAgo(timestamp) {
    const now = new Date();
    const published = new Date(timestamp);
    const diffMs = now - published;
    const diffHours = Math.floor(diffMs / (1000 * 60 * 60));
    const diffMins = Math.floor(diffMs / (1000 * 60));

    if (diffHours < 1) {
        return `${diffMins} minute${diffMins !== 1 ? 's' : ''} ago`;
    } else if (diffHours < 24) {
        return `${diffHours} hour${diffHours !== 1 ? 's' : ''} ago`;
    } else {
        const diffDays = Math.floor(diffHours / 24);
        return `${diffDays} day${diffDays !== 1 ? 's' : ''} ago`;
    }
}

// Update Metrics
function updateMetrics() {
    const filtered = filterArticles();
    const sources = new Set(filtered.map(a => a.source));

    document.getElementById('totalArticles').textContent = filtered.length;
    document.getElementById('totalSources').textContent = sources.size;
    document.getElementById('savedArticles').textContent = savedArticles.size;
}

// Update Last Updated Time
function updateLastUpdated() {
    const now = new Date();
    const timeString = now.toLocaleTimeString('en-US', {
        hour: '2-digit',
        minute: '2-digit'
    });
    document.getElementById('lastUpdated').textContent = timeString;
}

// Apply Filters
function applyFilters() {
    currentFilters.source = document.getElementById('sourceFilter').value;
    currentFilters.timeRange = parseInt(document.getElementById('timeFilter').value);

    renderArticles();
    updateMetrics();
}

// Refresh Data
function refreshData() {
    const btn = document.querySelector('.refresh-btn');
    btn.classList.add('loading');

    loadArticles().then(() => {
        btn.classList.remove('loading');
    });
}
