
from dotenv import load_dotenv

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS

# Load API key
load_dotenv()

# Initialize the same embedding model
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# Load the saved FAISS database
vector_store = FAISS.load_local(
    "spotify_faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

# Ask a question
question = "What database does the Spotify application use?"

# Search for the 3 most relevant chunks
results = vector_store.similarity_search(
    question,
    k=3
)

# Display the retrieved information
print("\nQuestion:", question)
print("\nRelevant information:\n")

for i, document in enumerate(results, start=1):
    print(f"\n--- Result {i} ---")
    print(document.page_content)
    print("Metadata:", document.metadata)
