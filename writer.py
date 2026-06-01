import json
from openai import OpenAI
import os

def generate_script(news_articles):
    """Uses OpenAI's reasoning model to generate a video script from news articles."""
    print("Generating script with OpenAI...")
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Format the news for the prompt
    news_text = "\n\n".join([f"Title: {article['title']}\nSummary: {article['summary']}" for article in news_articles])
    
    prompt = f"""
    You are an expert YouTube scriptwriter for a tech channel covering AI news.
    I will provide you with a list of recent AI news articles.
    
    IMPORTANT: 
    1. You MUST create exactly one scene per news article provided. If there are 3 articles, your JSON MUST contain exactly 3 scenes.
    2. The name of the company or entity involved in the news (e.g., OpenAI, Google, Anthropic, Cursor) MUST be explicitly mentioned in both the 'headline' and the 'spoken_text'.
    
    Format your response EXACTLY as a JSON object with this structure:
    {{
        "youtube_title": "A catchy, click-optimized title for the entire video (max 60 characters).",
        "youtube_description": "A full description summarizing the news covered in this video.",
        "youtube_tags": ["AI", "Tech News", "OpenAI"],
        "scenes": [
            {{
                "spoken_text": "The voiceover text to be read aloud for this scene. MUST mention the company/entity name.",
                "visual_prompt": "A detailed image generation prompt describing what should be on screen (e.g., 'A cinematic 3D render of a glowing artificial brain').",
                "stock_video_search_query": "A 1-3 word search query for stock footage related to the scene (e.g., 'server room', 'developer typing', 'robot').",
                "headline": "A short, catchy title for the scene (max 5 words). MUST include the company/entity name.",
                "bullet_points": ["First key takeaway", "Second key takeaway", "Third key takeaway"]
            }}
        ]
    }}
    
    News Articles:
    {news_text}
    """
    
    # Using gpt-4o as it officially supports JSON mode.
    # o-series models support structured output, but for a quick MVP, gpt-4o + json_object is very reliable.
    response = client.chat.completions.create(
        model="gpt-4o", 
        response_format={"type": "json_object"},
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    script_json = response.choices[0].message.content
    return json.loads(script_json)
