import os
import requests

def download_stock_video(query, output_filename):
    """Searches Pexels for a video matching the query and downloads it."""
    print(f"Searching Pexels for video: '{query}'...")
    
    api_key = os.getenv("PEXELS_API_KEY")
    if not api_key:
        print("No PEXELS_API_KEY found in .env. Skipping stock video.")
        return False
        
    url = f"https://api.pexels.com/videos/search?query={query}&per_page=1"
    headers = {"Authorization": api_key}
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        if not data.get("videos"):
            print("No videos found on Pexels for this query.")
            return False
            
        # Get the first video
        video_data = data["videos"][0]
        video_files = video_data.get("video_files", [])
        
        if not video_files:
            return False
            
        # Find an HD quality file (usually labelled 'hd' or 'sd')
        target_file = None
        for file in video_files:
            if file.get("quality") == "hd" and file.get("width", 0) >= 1280:
                target_file = file
                break
                
        # Fallback to the first available file if no HD found
        if not target_file:
            target_file = video_files[0]
            
        download_link = target_file.get("link")
        
        print(f"Downloading video from Pexels (ID: {video_data.get('id')})...")
        video_response = requests.get(download_link, stream=True)
        video_response.raise_for_status()
        
        with open(output_filename, 'wb') as f:
            for chunk in video_response.iter_content(chunk_size=8192):
                f.write(chunk)
                
        print(f"Successfully saved {output_filename}")
        return True
        
    except Exception as e:
        print(f"Error fetching stock video: {e}")
        return False
