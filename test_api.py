import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read API key
api_key = os.getenv("OPENAI_API_KEY")

# Verify API key
if api_key:
    print("OpenAI API Key loaded successfully!")
else:
    print("API Key not found. Check your .env file.")