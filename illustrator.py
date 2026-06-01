from google import genai
import os

def generate_image(prompt, output_filename):
    """Generates an image using Google's Imagen 3 API."""
    print(f"Generating image for: {output_filename}...")
    
    api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    try:
        # Using Imagen 3 to generate images
        result = client.models.generate_images(
            model='imagen-4.0-generate-001',
            prompt=prompt,
            config=dict(
                number_of_images=1,
                aspect_ratio="16:9",
                output_mime_type="image/jpeg"
            )
        )
        
        # The result object contains the generated images
        if result.generated_images:
            image_bytes = result.generated_images[0].image.image_bytes
            with open(output_filename, "wb") as f:
                f.write(image_bytes)
            print(f"Successfully saved {output_filename}")
        else:
            print("No image returned from Gemini.")
            
    except Exception as e:
        print(f"Error generating image: {e}")
        # Create a blank placeholder image if API fails
        try:
            from PIL import Image
            img = Image.new('RGB', (1920, 1080), color = (73, 109, 137))
            img.save(output_filename)
            print("Created fallback placeholder image.")
        except ImportError:
            print("Could not create fallback image (Pillow not installed).")
