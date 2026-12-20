
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

# Load API key from .env
load_dotenv()

# Initialize Gemini embedding model
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# Sample text
text = "Spotify allows users to create and manage playlists."

# Convert text into a numerical vector
vector = embeddings.embed_query(text)

# Display the result
print("Gemini embedding generated successfully!")
print("Vector dimensions:", len(vector))
print("First 10 values:", vector[:10])
