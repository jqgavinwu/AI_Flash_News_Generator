import os
from dotenv import load_dotenv
from scraper import get_latest_ai_news
from writer import generate_script
from speaker import generate_audio
from illustrator import generate_image
from stock_footage import download_stock_video
from editor import assemble_video

def main():
    # Load environment variables
    load_dotenv()
    
    # Ensure API keys are present
    if not os.getenv("OPENAI_API_KEY") or not os.getenv("GEMINI_API_KEY"):
        print("ERROR: Please set OPENAI_API_KEY and GEMINI_API_KEY in your .env file.")
        return
        
    # Ensure assets directory exists
    os.makedirs("assets", exist_ok=True)
    
    # 1. Scrape News
    news = get_latest_ai_news(limit=3) # Keep it small for MVP
    if not news:
        print("No news found.")
        return
        
    # 2. Generate Script
    script_data = generate_script(news)
    scenes = script_data.get("scenes", [])
    
    if not scenes:
        print("No scenes generated.")
        return
        
    print(f"Generated {len(scenes)} scenes. Processing assets...")
    
    # 3 & 4. Generate Assets
    for idx, scene in enumerate(scenes):
        print(f"\n--- Processing Scene {idx + 1}/{len(scenes)} ---")
        print(f"Text: {scene.get('spoken_text')}")
        print(f"Visual: {scene.get('visual_prompt')}")
        
        audio_file = f"assets/scene_{idx}.mp3"
        image_file = f"assets/scene_{idx}.jpg"
        video_file = f"assets/scene_{idx}.mp4"
        
        generate_audio(scene.get("spoken_text", ""), audio_file)
        
        # Try stock video
        query = scene.get("stock_video_search_query", "")
        success = False
        if query:
            success = download_stock_video(query, video_file)
            
        # Fallback to generated image if video fails or is missing
        if not success:
            generate_image(scene.get("visual_prompt", ""), image_file)
        
    # 5. Assemble Video
    assemble_video(scenes, "final_ai_news.mp4")
    print("\nDONE! Your video 'final_ai_news.mp4' is ready.")

if __name__ == "__main__":
    main()
