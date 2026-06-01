from openai import OpenAI
import os

def generate_audio(text, output_filename):
    """Generates speech from text using OpenAI TTS."""
    print(f"Generating audio for: {output_filename}...")
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    response = client.audio.speech.create(
        model="tts-1",
        voice="alloy",
        input=text
    )
    
    response.stream_to_file(output_filename)
