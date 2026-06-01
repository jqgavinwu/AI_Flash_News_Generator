from moviepy import ImageClip, AudioFileClip, VideoFileClip, concatenate_videoclips, vfx
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import textwrap
import os

def assemble_video(scenes, output_filename="final_video.mp4"):
    """Assembles audio and visuals (video or image) into a final video with static text overlay."""
    print("Assembling the final video...")
    video_clips = []
    
    for idx, scene in enumerate(scenes):
        audio_path = f"assets/scene_{idx}.mp3"
        image_path = f"assets/scene_{idx}.jpg"
        video_path = f"assets/scene_{idx}.mp4"
        
        if not os.path.exists(audio_path):
            print(f"Skipping scene {idx} due to missing audio.")
            continue
            
        audio_clip = AudioFileClip(audio_path)
        duration = audio_clip.duration
        
        # Get text data
        headline = scene.get("headline", "")
        bullet_points = scene.get("bullet_points", [])
        
        # We need a font. Try Arial, fallback to default
        try:
            # On Windows, arial.ttf is usually available
            font_headline = ImageFont.truetype("arial.ttf", 80)
            font_bullet = ImageFont.truetype("arial.ttf", 50)
        except IOError:
            font_headline = ImageFont.load_default()
            font_bullet = ImageFont.load_default()

        # The text overlay function
        def draw_text_overlay(img_array, hl=headline, bps=bullet_points):
            # img_array is numpy array representing the frame (RGB)
            img = Image.fromarray(img_array).convert("RGBA")
            draw = ImageDraw.Draw(img, "RGBA")
            
            overlay_width = 1000
            draw.rectangle([(0, 0), (overlay_width, 1080)], fill=(0, 0, 0, 150))
            
            wrapped_headline = textwrap.fill(hl, width=20)
            draw.text((100, 100), wrapped_headline, font=font_headline, fill=(255, 255, 255, 255))
            
            y_offset = 350
            for bullet in bps:
                wrapped_bullet = textwrap.fill(f"• {bullet}", width=35)
                draw.text((100, y_offset), wrapped_bullet, font=font_bullet, fill=(200, 200, 255, 255))
                lines = wrapped_bullet.count('\n') + 1
                y_offset += 60 * lines + 30
                
            img = img.convert("RGB")
            return np.array(img)

        # Check if we have a stock video downloaded
        if os.path.exists(video_path):
            print(f"Using stock video for scene {idx}")
            try:
                base_clip = VideoFileClip(video_path)
                
                # Resize to 1920x1080 using the new vfx.Resize effect
                base_clip = base_clip.with_effects([vfx.Resize((1920, 1080))])
                # A safer approach is to just resize. If aspect ratio is off, it might stretch slightly.
                # To be completely safe with moviepy 2.x crop API changes, we just resize.
                
                # Loop if too short, trim if too long
                if base_clip.duration < duration:
                    base_clip = base_clip.with_effects([vfx.Loop(duration=duration)])
                else:
                    base_clip = base_clip.subclipped(0, duration)
                    
                # Apply text overlay to every frame
                base_clip = base_clip.image_transform(draw_text_overlay)
                video_clip = base_clip.with_audio(audio_clip)
                video_clips.append(video_clip)
                continue
            except Exception as e:
                print(f"Error processing stock video {video_path}: {e}")
                # Fall through to try image if video fails

        # Fallback to Image
        if os.path.exists(image_path):
            print(f"Using generated image for scene {idx}")
            try:
                base_img = Image.open(image_path).convert("RGBA")
                base_img = base_img.resize((1920, 1080))
                
                # Convert base image to numpy array, apply text once
                img_array = np.array(base_img.convert("RGB"))
                final_img_array = draw_text_overlay(img_array)
                
                video_clip = ImageClip(final_img_array).with_duration(duration)
                video_clip = video_clip.with_audio(audio_clip)
                video_clips.append(video_clip)
            except Exception as e:
                print(f"Error loading image {image_path}: {e}")
                continue
        else:
            print(f"No visuals found for scene {idx}")

    if not video_clips:
        print("No clips to assemble!")
        return
        
    # Concatenate all clips
    final_video = concatenate_videoclips(video_clips, method="compose")
    
    # Write the result to a file
    final_video.write_videofile(output_filename, fps=24, codec="libx264", audio_codec="aac")
    print(f"Video saved as {output_filename}")
    
    # Close resources to prevent Windows OS handle errors during cleanup
    try:
        final_video.close()
        for clip in video_clips:
            clip.close()
    except Exception:
        pass
