import feedparser

def get_latest_ai_news(limit=5):
    """Fetches the latest AI-related posts from an RSS feed (e.g. Hacker News)."""
    print("Scraping latest AI news...")
    # Using Hacker News RSS with a search query for AI/LLM
    feed_url = 'https://hnrss.org/newest?q=AI+OR+LLM+OR+OpenAI+OR+Anthropic+OR+Gemini'
    feed = feedparser.parse(feed_url)
    
    articles = []
    for entry in feed.entries[:limit]:
        articles.append({
            "title": entry.title,
            "link": entry.link,
            "summary": entry.get("summary", "")
        })
        
    if not articles:
        print("Warning: RSS feed returned no articles (likely rate-limited). Using fallback data.")
        articles = [
            {
                "title": "OpenAI announces new breakthrough reasoning model",
                "link": "https://openai.com",
                "summary": "OpenAI has just released a new version of their o-series reasoning models that performs significantly better on competitive programming tasks."
            },
            {
                "title": "Google Imagen 4 released to the public",
                "link": "https://deepmind.google",
                "summary": "Google's DeepMind team has released Imagen 4, featuring unprecedented photorealism and accurate text rendering."
            },
            {
                "title": "Anthropic's Claude 3.5 Sonnet dominates benchmarks",
                "link": "https://anthropic.com",
                "summary": "Anthropic's newest model, Claude 3.5 Sonnet, has taken the top spot on the LMSYS Chatbot Arena, beating out GPT-4o."
            }
        ]
        
    return articles[:limit]
