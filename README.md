# AI Flash: Automated AI News Video Generator

An automated Python pipeline that generates 1080p YouTube-ready videos summarizing the latest AI news. 

It scrapes the latest news, uses an LLM to write a script, converts the script to a lifelike voiceover, fetches relevant high-definition stock footage (or generates AI imagery), and stitches it all together with animated text overlays.

## Features
* **Automated Data Ingestion**: Pulls the latest AI news via RSS.
* **LLM Scriptwriter**: Uses OpenAI's reasoning models to condense news into a conversational YouTube script.
* **Dynamic Visuals**: Uses the Pexels API to download HD stock video backgrounds. Falls back to Google's Imagen 4 for AI image generation.
* **MoviePy Editing**: Automatically loops/trims video, overlays the voiceover, and adds a sleek dark sidebar with the headline and bullet points to every frame.

## Prerequisites
* Python 3.10+
* Free API Keys from:
  * [OpenAI](https://platform.openai.com/) (Script & Voiceover)
  * [Google AI Studio](https://aistudio.google.com/) (Imagen 4 Fallback)
  * [Pexels](https://www.pexels.com/api/) (Stock Video)

## Setup

1. **Clone the repository**
2. **Set up your environment variables**
   Rename `.env.example` to `.env` and paste in your API keys:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   GEMINI_API_KEY=your_gemini_api_key_here
   PEXELS_API_KEY=your_pexels_api_key_here
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the pipeline**
   ```bash
   python main.py
   ```
   The final video will be saved as `final_ai_news.mp4`.
