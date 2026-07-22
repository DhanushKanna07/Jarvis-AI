import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Read Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY is None:
    raise ValueError("Gemini API Key not found.")